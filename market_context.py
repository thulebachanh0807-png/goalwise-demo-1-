"""Public CPI context for the GoalWise prototype.

Uses the National Statistics Office's public CPI archive, with a dated
manually-verified snapshot when the upstream publication cannot be parsed.
A published CPI observation is NOT an inflation forecast or a product-price feed.
"""
from __future__ import annotations

from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from threading import Lock
from urllib.parse import urljoin, urlparse
import json
import re
import time

import requests

ARCHIVE_URL = "https://www.nso.gov.vn/cpi-vi/"
SNAPSHOT_FILE = Path(__file__).resolve().with_name("market_context.json")
_TTL_SECONDS = 6 * 3600
_LOCK = Lock()
_CACHE = {"time": 0.0, "value": None}
MONTH_WORDS = {
    "mười hai": 12, "mười một": 11, "mười": 10, "chín": 9, "tám": 8,
    "bảy": 7, "sáu": 6, "năm": 5, "bốn": 4, "ba": 3, "hai": 2, "một": 1,
}


class ExtractLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href", "")
            self.current = {"href": href, "text": ""}

    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.current is not None:
            self.links.append(self.current)
            self.current = None


class ExtractText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.ignored += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.ignored = max(0, self.ignored - 1)

    def handle_data(self, data):
        if not self.ignored:
            self.parts.append(data)

    def text(self):
        return re.sub(r"\s+", " ", " ".join(self.parts)).strip()


def _official_get(url):
    resp = requests.get(
        url, timeout=(3, 6),
        headers={"User-Agent": "GoalWise-yofi-market-context/1.0",
                 "Accept": "text/html"},
    )
    resp.raise_for_status()
    if urlparse(resp.url).hostname not in ("nso.gov.vn", "www.nso.gov.vn"):
        raise ValueError("CPI source redirected outside NSO")
    if len(resp.content) > 1_000_000:
        raise ValueError("Unexpected CPI source size")
    return resp.text


def _parse_cpi(article_text):
    # Accept only a CPI-average, year-on-year observation explicitly describing
    # a number of months and a reporting year. Do not confuse monthly CPI,
    # year-over-year CPI for one month, and an annual CPI forecast.
    month_names = "|".join(re.escape(x) for x in MONTH_WORDS)
    pattern = (
        r"(?:Bình quân|Tính chung)\s+"
        r"(?P<month>" + month_names + r"|\d{1,2})\s+tháng\s+năm\s+"
        r"(?P<year>20\d{2})\s*[,;:.]?\s*"
        r"(?:chỉ số giá tiêu dùng\s*\\(CPI\\)|CPI)\s+tăng\s+"
        r"(?P<value>\d{1,2}[,.]\d{1,2})\s*%"
    )
    match = re.search(pattern, article_text, flags=re.I)
    if not match:
        return None
    month_string = match.group("month").lower()
    month = MONTH_WORDS.get(month_string, int(month_string) if month_string.isdigit() else 0)
    year = int(match.group("year"))
    rate = float(match.group("value").replace(",", "."))
    today = datetime.now(timezone.utc)
    if not (1 <= month <= 12 and 2020 <= year <= today.year and 0 <= rate <= 30):
        return None
    period = f"{year:04d}-{month:02d}"
    # A CPI release period must not point into the future.
    if period > today.strftime("%Y-%m"):
        return None
    date_match = re.search(r"Ngày đăng:\s*(\d{2})/(\d{2})/(20\d{2})", article_text)
    publication_date = (
        f"{date_match.group(3)}-{date_match.group(2)}-{date_match.group(1)}"
        if date_match else None
    )
    return {"cpi_percent": rate, "reference_period": period,
            "published_at": publication_date}


def _latest_official_cpi():
    parser = ExtractLinks()
    parser.feed(_official_get(ARCHIVE_URL))
    urls = []
    for link in parser.links:
        href = urljoin(ARCHIVE_URL, link["href"])
        host = urlparse(href).hostname
        text = link["text"].lower()
        if host not in ("nso.gov.vn", "www.nso.gov.vn"):
            continue
        if (("chỉ số giá tiêu dùng" in text or "chi-so-gia-tieu-dung" in href)
                and "/du-lieu-va-so-lieu-thong-ke/" in href):
            urls.append(href)
    # The official archive lists the newest releases first. Checking at most the
    # three newest matches avoids indexing arbitrary older website content.
    for url in list(dict.fromkeys(urls))[:3]:
        article = ExtractText()
        article.feed(_official_get(url))
        data = _parse_cpi(article.text())
        if data:
            return {
                "metric": "CPI bình quân so với cùng kỳ năm trước",
                "cpi_percent": data["cpi_percent"],
                "reference_period": data["reference_period"],
                "published_at": data["published_at"],
                "source": "Cục Thống kê - Bộ Tài chính",
                "source_url": url,
                "status": "official_website",
                "note": "Dữ liệu CPI đã công bố, không phải dự báo lạm phát hoặc giá sản phẩm.",
            }
    raise ValueError("No unambiguous official CPI-average figure found")


def get_market_context():
    now = time.monotonic()
    if _CACHE["value"] is not None and now - _CACHE["time"] < _TTL_SECONDS:
        return dict(_CACHE["value"])

    with _LOCK:
        now = time.monotonic()
        if _CACHE["value"] is not None and now - _CACHE["time"] < _TTL_SECONDS:
            return dict(_CACHE["value"])
        snapshot = json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
        result = dict(snapshot)
        result["status"] = "verified_snapshot"
        try:
            current = _latest_official_cpi()
            if current["reference_period"] >= snapshot["reference_period"]:
                result = current
        except (ValueError, requests.RequestException, UnicodeError):
            pass
        result["checked_at_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        _CACHE["time"], _CACHE["value"] = time.monotonic(), result
        return dict(result)
