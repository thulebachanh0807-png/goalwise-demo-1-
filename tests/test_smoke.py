"""GoalWise V13 source-package smoke tests; no live Gemini API calls or real banking."""
from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import time
import unittest
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "index.html",
    "app.py",
    "market_context.py",
    "market_context.json",
    "evidence.json",
    "data/evidence.json",
    "data/rates.json",
    "requirements.txt",
    "START_WINDOWS.bat",
    "START_MAC_LINUX.sh",
]

class GoalWisePackageTests(unittest.TestCase):
    def test_complete_required_files(self):
        for name in REQUIRED:
            with self.subTest(path=name):
                self.assertTrue((ROOT / name).is_file(), f"Missing {name}")

    def test_all_json_data_valid(self):
        for name in ["market_context.json", "evidence.json", "data/evidence.json", "data/rates.json"]:
            with self.subTest(file=name):
                payload = json.loads((ROOT / name).read_text(encoding="utf-8"))
                self.assertIsInstance(payload, dict)
                self.assertTrue(payload)

    def test_reference_data_has_date_and_source(self):
        rates = json.loads((ROOT / "data/rates.json").read_text(encoding="utf-8"))
        context = json.loads((ROOT / "market_context.json").read_text(encoding="utf-8"))
        self.assertEqual(rates["as_of"], "2026-11-25")
        self.assertIn("banks", rates)
        self.assertTrue(rates["banks"])
        self.assertIn("source_url", rates)
        self.assertTrue(context["source_url"].startswith("https://"))
        self.assertIn("reference_period", context)

    def test_python_source_compiles(self):
        for name in ["app.py", "market_context.py"]:
            with self.subTest(file=name):
                src = (ROOT / name).read_text(encoding="utf-8")
                compile(src, name, "exec")

    def test_html_contains_main_demo_flows(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for text in ["GoalWise", "Tạo đề xuất", "Mục tiêu", "Tiết kiệm", "Chế độ Demo",
                     "Bật thông báo chi tiêu tự động", "Xem ngân sách chi tiết từng tháng",
                     "Chọn thời điểm gửi và so sánh ngân hàng"]:
            with self.subTest(label=text):
                self.assertIn(text, html)

    def test_no_literal_key_leaked_in_text_files(self):
        for p in ROOT.rglob("*"):
            if not p.is_file() or p.suffix not in {".html", ".py", ".json", ".md", ".txt", ".sh", ".bat"}:
                continue
            src = p.read_text(encoding="utf-8", errors="replace")
            patterns = [
                r"AIza[0-9A-Za-z_-]{32,}",
                r"ghp_[A-Za-z0-9]{35,}",
                r"sk-[A-Za-z0-9]{30,}",
                r"AKIA[0-9A-Z]{16}",
                r"(?im)^\s*GEMINI_API_KEY\s*=\s*[\"']?[A-Za-z0-9_-]{30,}[\"']?\s*$",
            ]
            for pat in patterns:
                self.assertIsNone(re.search(pat, src), f"Potential secret in {p.relative_to(ROOT)}")

    def test_offline_health_endpoint_and_front_page(self):
        # Local loopback only; no external network calls and no Gemini key.
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        env = os.environ.copy()
        env["PORT"] = str(port)
        env.pop("GEMINI_API_KEY", None)
        server = subprocess.Popen(
            [sys.executable, "app.py"], cwd=str(ROOT), env=env,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        try:
            deadline = time.monotonic() + 5
            health = None
            while time.monotonic() < deadline:
                try:
                    with urlopen(f"http://127.0.0.1:{port}/api/health", timeout=0.7) as r:
                        health = json.load(r)
                    break
                except Exception:
                    if server.poll() is not None:
                        self.fail(f"GoalWise backend quit unexpectedly ({server.returncode})")
                    time.sleep(0.15)
            self.assertIsNotNone(health, "Backend did not open /api/health")
            self.assertEqual(health["version"], "GoalWise V13")
            self.assertFalse(health["ai_ready"])
            with urlopen(f"http://127.0.0.1:{port}/", timeout=2) as r:
                body = r.read()
            self.assertIn(b"GoalWise", body)
        finally:
            server.terminate()
            try:
                server.wait(timeout=2)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait(timeout=2)

if __name__ == "__main__":
    unittest.main()
