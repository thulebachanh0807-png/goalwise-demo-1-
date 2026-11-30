# GoalWise AI V13 — Tài liệu mã nguồn và hướng dẫn triển khai
**Cuộc thi:** Imagine the Future Workspace (Human Centered. AI Powered)  
**Nhóm:** yofi  
**Chủ đề:** Trợ lý AI — quản lý ngân sách và tiết kiệm theo mục tiêu  
**Mã nguồn:** toàn bộ tệp trong thư mục này, bao gồm frontend, backend, data và mã lịch sử.

## 1. Cách chạy sản phẩm
**Không cần AI / xem nhanh:** Giải nén ZIP rồi mở `index.html` trên Chrome/Edge. Giao diện, các phép tính tài chính và quy tắc offline hoạt động ngay.

**Chạy bản có kết nối Gemini (cần API key hợp lệ):**
1. Cài Python 3.10 trở lên.
2. Trong thư mục gốc, chạy:
   ```bash
   python -m pip install -r requirements.txt
   python app.py
   ```
3. Mở **http://127.0.0.1:8768**.
4. Để bật AI, trước khi khởi chạy server, thiết lập biến môi trường `GEMINI_API_KEY`. Có thể thiết lập `GEMINI_MODEL` phù hợp với model được tài khoản Google cho phép. **Không nhập key vào tệp mã nguồn, ZIP hoặc client JavaScript.**
5. Mở `/api/health` và `/api/ai-check` để kiểm tra cấu hình/quyền model; sau đó thử “AI gợi ý mức chi” và “Tạo đề xuất” trong giao diện.

**Lối tắt:** Windows chạy `START_WINDOWS.bat`; macOS/Linux chạy `bash START_MAC_LINUX.sh`. Render: build `pip install -r requirements.txt`, start `python app.py`, cấu hình API key tại mục Environment.

## 2. Công nghệ, thư viện nguồn mở và công cụ AI
| Thành phần | Công nghệ / công cụ | Mục đích |
|---|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript | Màn hình, biểu đồ CSS, nhập mục tiêu, ngân sách, theo dõi, mô phỏng và in PDF |
| Backend | Python 3.10+, `http.server.ThreadingHTTPServer` | Cung cấp giao diện, xử lý yêu cầu AI và xác thực đề xuất |
| Thư viện nguồn mở | `requests>=2.31,<3` (xem `requirements.txt`) | Gọi HTTP tới Google Gemini REST API |
| Thư viện chuẩn | `json`, `os`, `pathlib`, `collections`, `datetime`, `threading`, `re`, `urllib.parse`, v.v. | Xử lý dữ liệu, cấu hình và yêu cầu HTTP |
| Công cụ AI | Google Gemini REST API (khi được cấu hình) | Gợi ý mức chi, phân bổ ngân sách, giải thích rủi ro và lựa chọn phương án đã tính sẵn |
| Chế độ dự phòng | Thuật toán quy tắc trong frontend | Chạy được khi không có AI hoặc phản hồi AI không hợp lệ |
| Lưu trữ demo | `localStorage` của trình duyệt | Lưu trạng thái thử nghiệm trên thiết bị |

**Công cụ AI dùng trong quá trình phát triển:** ChatGPT (OpenAI) hỗ trợ trao đổi ý tưởng, soạn thảo, rà soát mã nguồn và tài liệu; Google Gemini được thiết kế làm mô hình suy luận trong ứng dụng khi API hoạt động. Nhóm có tìm hiểu AWS Bedrock/Kiro nhưng các công cụ này **không phải runtime của bản V13 Gemini**; không nên kê khai như tích hợp đang vận hành.

Mã nguồn **không yêu cầu React, npm, AWS Bedrock hay cơ sở dữ liệu tài khoản người dùng** để chạy bản hiện tại. Mã model có thể thay đổi tùy quyền và quota API; không khẳng định suy luận AI trực tuyến đã thành công chỉ vì biến API key tồn tại.

## 3. AI thực hiện phần nào?
- **`floors`:** Gemini gợi ý ngưỡng tối thiểu ở các nhóm chi tiêu linh hoạt; người dùng xác nhận.
- **`budget`:** Gemini đề xuất cách phân bổ các khoản linh hoạt; bộ xác thực từ chối đề xuất vi phạm mức tối thiểu hoặc thay đổi khoản đã khóa/bảo vệ.
- **`alert`:** Gemini có thể bổ sung giải thích cho rủi ro phát sinh sau giao dịch mô phỏng.
- **`bank` và `adapt`:** Backend có tác vụ để mô hình chọn/giải thích phương án từ các lựa chọn đã được tính toán hoặc giới hạn trước; không tự bịa dữ liệu tiền, kỳ hạn hay lãi suất.
- **Phần không phải AI:** tính số tiền cần góp/tháng, dòng tiền, tìm thời hạn thay thế, ngưỡng cảnh báo cơ bản, lộ trình tích lũy và xuất PDF đều dựa trên công thức/quy tắc.

## 4. Tài sản có sẵn và dữ liệu sử dụng
| Tài sản | Tệp hoặc vị trí | Ghi chú |
|---|---|---|
| Giao diện, phong cách, biểu đồ, logo chữ | `index.html` | HTML/CSS tự triển khai, không tích hợp ảnh stock hoặc UI library từ CDN |
| Hồ sơ Minh Anh và giao dịch 3 tháng | Hàm tạo dữ liệu trong `index.html` | Dữ liệu **giả lập**, không phải tài khoản MoMo thật |
| Dữ liệu tham chiếu kinh tế/tài chính | `evidence.json`, `data/evidence.json` | Các thông tin và URL nguồn tham khảo có ghi ngày, không phải dữ liệu realtime |
| Dữ liệu so sánh lãi suất | `data/rates.json`, nội dung Bank Matcher trong `index.html` | Mẫu/snapshot tại thời điểm thu thập; cần đối chiếu nguồn ngân hàng trước khi giao dịch |
| Bộ mã nguồn lịch sử | `legacy/` | Phục vụ đối chiếu phiên bản, **không** dùng làm phiên bản chạy chính |
| Công cụ khởi động/kiểm tra | `START_WINDOWS.bat`, `START_MAC_LINUX.sh`, `build.py` | Chạy ứng dụng và kiểm tra tính nguyên vẹn của V13 |

Nguồn đọc trong bản demo gồm Tổng cục Thống kê Việt Nam (CPI, SCOLI, khảo sát mức sống), CFPB, SEC, NIST và các trang sản phẩm/nguyên tắc tiền gửi của ngân hàng. Các URL gốc được ghi trong dữ liệu tham khảo và trong mục **“Cơ sở đề xuất và giới hạn dữ liệu”** trên giao diện. Chúng không thay thế báo giá trực tiếp.

## 5. Danh sách mã nguồn trong ZIP
```text
README.md                 README duy nhất: cách chạy, công nghệ, mã nguồn, thư viện, AI và tài sản
index.html                Frontend V13, nhúng Bank Matcher V8
app.py                    Backend Python / Gemini API
requirements.txt          Thư viện Python
build.py                  Kiểm tra tính nguyên vẹn V13
START_WINDOWS.bat         Chạy trên Windows
START_MAC_LINUX.sh        Chạy trên macOS/Linux
HUONG_DAN_NHANH.txt       Ghi chú cách sử dụng
evidence.json             Nguồn tham khảo
data/evidence.json        Bộ dữ liệu tham khảo
data/rates.json           Bảng lãi suất minh họa
legacy/                   Mã phiên bản cũ
.gitignore                Loại bỏ tệp chứa key và tệp build cục bộ
```

## 6. Phạm vi và giới hạn
- Đây là nguyên mẫu độc lập của **yofi**, không phải tính năng MoMo chính thức; **không** kết nối tài khoản MoMo, không đọc giao dịch thật, không chuyển tiền và không mở sổ tiết kiệm.
- Không nhập OTP, mật khẩu hay thông tin nhận dạng/tài chính cá nhân thật. Dùng dữ liệu mẫu khi quay video và trình diễn.
- Chế độ Gemini phụ thuộc cấu hình server, quyền model, quota và kết nối; chế độ offline là dự phòng bằng quy tắc.
- Đề xuất tài chính và lãi suất chỉ mang tính minh họa. Quyết định thực tế cần kiểm tra điều kiện ngân hàng và người dùng tự phê duyệt.
- Không đính kèm API key, tệp `.env` hay bí mật triển khai trong ZIP.

**Kiểm tra nhanh:** đồng ý dữ liệu → xem tổng quan → tạo mục tiêu → xác nhận mức chi tối thiểu → tạo đề xuất → phê duyệt → bật giám sát giao dịch mô phỏng → mở tiết kiệm/so sánh → thử mục tiêu không khả thi → xuất báo cáo thu–chi PDF.


---

# Technical appendix (English)

The following notes preserve the original V13 developer instructions, backend endpoint details, deployment cautions, and test scenarios for technical review.

## GoalWise V13 — Gemini Free Tier Edition

This release is based on the supplied **GoalWise_V13_AWS(1).zip**. Its human-centered budget logic and V8 Bank Matcher are retained. The **AWS Bedrock** integration has been replaced with a **Google Gemini REST API** backend so the team can test a Free Tier key without configuring AWS.

> Independent concept inspired by MoMo's colors. Not an official MoMo product. Does not connect payment accounts, make deposits or execute financial transactions. Bank interest rates are dated examples, not live quotes.

## What's in V13

- 3-month synthetic transaction history, refunds excluded from spending, internal transfers excluded from expenses.
- Goal setup and contextual CPI / SCOLI information.
- AI-proposed optional-category spending floors **only after confirmation**, draft budgeting and explicit budget approval.
- Recovery-mode budgeting for insufficient income: monitor spending but block saving/banking until a new feasible plan is approved.
- Tracking, synthetic transactions, notifications and manual review/correction.
- Savings journey plus embedded V8 Bank Matcher with dated indicative bank rates.
- **Export thu–chi PDF** from the budget/monitoring screen using the browser Print → **Save as PDF**. Bank options and rates are excluded from this export.
- Gemini AI tasks: suggest floors, allocate feasible budget adjustments, explain spending risk, select Bank Matcher option B from a prefiltered list.
- Offline rule-based backup for when Gemini is not configured or does not return a valid plan.

## Run on Render (already linked to GitHub)

1. Upload/commit `index.html`, `app.py`, `evidence.json`, `requirements.txt`, and README/launcher to the root of your existing repository.
2. Render Web Service should use build command `pip install -r requirements.txt` and start command **`python app.py`**. No AWS credentials or boto3 are required.
3. Under Render → Environment, keep `GEMINI_API_KEY` as a secret variable. Optional `GEMINI_MODEL=gemini-3.5-flash-lite`. If Google does not provide the model, review `/api/ai-check` and change the model to an actually supported Free Tier Flash-Lite model.
4. Delete unused `BEDROCK_MODEL_ID`, `AWS_BEARER_TOKEN_BEDROCK`, AWS runtime keys and old OpenAI keys to avoid confusion, if present. Do **not** share an API key.
5. Deploy; then visit `/api/health`, `/api/ai-check`, and test one AI interaction. **`ready: true` proves a key is set, not that requests succeeded.**
6. To reduce abuse on a public demo, `GOALWISE_AI_MAX_CALLS_PER_HOUR` defaults to 35 for the entire server. This is a basic in-memory guardrail only; production requires user authentication, request throttling and cost controls.

## Local offline preview

Open `index.html` in a browser without running a server. The user interface and deterministic finance calculations run without any API key. Browser storage is local to the browser used; demo state can be reset from the Demo screen.

## Local AI preview (Windows)

Install Python 3.10+, set `GEMINI_API_KEY` as an OS environment variable (not in the code), then double-click `START_WINDOWS.bat`. The app starts on `http://127.0.0.1:8768`.

macOS / Linux: `python3 -m pip install -r requirements.txt`, `export GEMINI_API_KEY="<private-key>"`, `python3 app.py`.

## Backend API

- `GET /api/health` — returns `ready`, `ai_ready`, `provider`, model and version; no external API call.
- `GET /api/ai-check` — checks Google's model catalog with your key; does not generate text.
- `POST /api/ai` — accepts task `floors|budget|alert|bank` and a synthetic `payload`; validates response before sending it to the UI. The key remains server-side.

The `budget` task reconciles the AI-proposed draft to the **exact feasible target reduction** without lowering protected or locked categories. The `bank` task can only return a candidate that the existing financial engine has calculated. All bank and budget results remain examples, not guarantees.

## Data and privacy

The data in `evidence.json` are historical national/regional reference points; **not granular local prices or minimum individual living costs**. CPI is not a forward forecast. The V13 bank matrix is copied from the uploaded archive and explicitly says it has not been freshly verified. The app does not silently update bank rates.

Do not enter real bank credentials, OTPs, personal identifiers, or sensitive financial information. Google Gemini's Free Tier has separate data-handling terms; use synthetic amounts for the competition demo. All actual AI inference requires a Google project that has a working API key, appropriate model access and remaining free quota. Live inference has **not** been tested in this environment.

## Verification

- Python backend compiled.
- JavaScript parsed successfully with Node.
- Browser mobile flows tested: consent → goal → budget → approve → monitor → saving journey → embedded Bank Matcher.
- PDF print action tested to include only income/expenses/cash-flow.
- Mock Gemini request and bound-check tests passed.
- Live Render deployment and actual Google inference remain to be confirmed in your account.

## Adaptive planning & unexpected expenses (30 Nov 2026)

GoalWise V13 now treats an **unrealistic deadline** as an opportunity to adjust the plan, not as a form error. Budget values continue to be calculated with deterministic arithmetic even if Gemini cannot answer.

- If a 2-month goal cannot be funded, the Plan screen displays the **monthly gap** and, when a feasible date exists within 120 months, a **longer suggested deadline**. Gemini can choose and explain one of the precomputed responses (extend, review flexible spending, increase cash flow, or monitor first). It cannot invent a bank rate, salary, date or expenditure amount.
- If the chosen goal cannot be funded even with a longer horizon, GoalWise states that no feasible date was found under the assumptions. Users can still navigate and choose a **recovery/monitoring plan**. The banking stage remains restricted until the budget is appropriate for saving.
- In Monitoring, enable simulated tracking and tap **Y tế đột xuất +500.000 ₫** to test a new health expense where the previous budget was zero. The system records the cost immediately and previews how much can be moved from **subscriptions, leisure and shopping**, respecting category locks, user-confirmed floors and spending already incurred. Housing, health, education and other essential categories are never cut to fund medical needs.
- A Gemini **adapt** task may choose the priority of flexible categories and provide an explanation, but the browser independently computes every amount and protects category bounds. Without Gemini, the same scenario works using fixed priority.
- The preview does **not** silently update the user's approved budget. Tap **Áp dụng cho tháng này** to accept. If the movable balance is insufficient, GoalWise displays the uncovered amount and the reduced savings outlook. Rejecting the preview leaves the old plan intact while actual spending remains recorded.
- The extra medical cost is a **one-off current-month scenario**. The approved baseline for following months is not overwritten. The income/expense PDF shows current recorded spending and this month's adjusted budget; future projection rows use the normal budget.
- When the user's historic amount is changed to zero, an obsolete minimum-spending input is clamped to the new current amount, preventing the older validation dead-end. Confirmation is still explicitly required to approve a plan.

**How to test:** Run Render with `python app.py`, open Plan and choose a target that exceeds savings capacity; then test the adjusted deadline and recovery navigation. After approving a sample plan, enable Monitor → choose Y tế +500.000 ₫ → inspect preview → tap Gemini explanation (optional) → confirm or decline. Use a second larger medical expense to verify that uncovered costs are explained instead of causing a crash.

**Limitations:** In-app financial information is illustrative. The scenario uses synthetic transactions, not live MoMo transaction feeds, and the price-context database cannot verify category-level expenses by location. A Free Tier model or API key may lack access/quota; successful provider inference on the user’s Render account still must be tested.
