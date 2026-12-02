# GoalWise V13 — Gemini Free Tier Edition (yofi)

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


## Bối cảnh thị trường tự động (bản thử nghiệm tháng 12/2026)

**Vì sao bỏ ô “Lạm phát giả định %/năm”?** Người dùng không phải tự đoán một chỉ số kinh tế. Trên màn hình tạo mục tiêu, GoalWise hiển thị **CPI bình quân so với cùng kỳ đã được công bố**, kỳ tham chiếu và liên kết tới Cục Thống kê. Không được hiểu CPI là mức tăng giá chắc chắn của laptop hay một hàng hóa cụ thể.

**Cách lấy dữ liệu:** `GET /api/market-context` ở `app.py` gọi `get_market_context()` trong `market_context.py`. Bộ cập nhật kiểm tra trang lưu trữ CPI chính thức của Cục Thống kê (`https://www.nso.gov.vn/cpi-vi/`) và chỉ nhận tỷ lệ **CPI bình quân so với cùng kỳ** có kỳ tham chiếu rõ ràng. Kết quả được đệm 6 giờ. Nếu không truy cập được hoặc không phân tích chắc chắn số liệu mới, server trả bản tham chiếu đã xác minh trong `market_context.json` (4,57% cho 10 tháng đầu 2026, công bố 03/11/2026). Giao diện hiển thị rõ nguồn/trạng thái; không nhận số không có căn cứ.

**AI ứng dụng ra sao:** Mỗi lần gọi các tác vụ Gemini qua `POST /api/ai`, server chủ động chèn `market_context` từ dữ liệu có nguồn (không dùng con số do trình duyệt tự gửi). Gemini có thể dùng bối cảnh CPI cùng thu nhập, chi tiêu và mục tiêu để **giải thích áp lực sức mua và gợi ý điều chỉnh các danh mục linh hoạt**. Bộ tính toán và bộ xác minh vẫn quyết định tiền/thời hạn theo số liệu thật của tình huống mô phỏng, không cho AI tự cắt chi phí thiết yếu hay tạo dữ liệu thị trường.

**Kịch bản so sánh:** Ứng dụng hiển thị khoản góp bổ sung *nếu giả định* giá mục tiêu tăng theo tốc độ CPI bình quân lịch sử, nhưng **không tự cộng tỷ lệ đó vào giá sản phẩm, không thay đổi mục tiêu đã duyệt và không coi kịch bản là dự báo**. Với các sản phẩm điện tử như laptop, diễn biến giá thực tế có thể khác CPI rất nhiều.

**Giới hạn:** Website thống kê có thể thay đổi cấu trúc; khi đó hệ thống trở lại bản lưu có ngày, không “bịa” số mới. Khả năng cập nhật từ website và suy luận Gemini thực tế trên Render còn phụ thuộc kết nối, API key và quyền model; cần kiểm thử trên deployment trước khi tuyên bố hoạt động live. Dữ liệu tỉnh/thành và giá sản phẩm riêng chưa được tự động lấy.


## Cập nhật: Kế hoạch thích ứng khi có chi phí đột xuất (02/12/2026)

**Vấn đề giải quyết:** Một kế hoạch ban đầu đạt mục tiêu có thể trở thành không khả thi sau khi ghi nhận khoản chi mới. GoalWise không tiếp tục khẳng định “đạt mục tiêu đúng hạn” chỉ vì đã từng duyệt kế hoạch.

**Cách sử dụng:** Vào **Mục tiêu**, bật thông báo và thử nút **Y tế đột xuất +500.000 ₫** hoặc ghi thêm một giao dịch giả lập. Ứng dụng cập nhật phần tiết kiệm khả dụng của tháng hiện tại, dự báo tổng tích lũy tại thời hạn đã đặt và hiển thị khoảng thiếu. Xem cùng kết quả tại trang **Tiết kiệm**.

**Phương án được kiểm tra:** (1) Bù phần thiếu bằng cách giảm những khoản linh hoạt của **các tháng tiếp theo**, với mức giảm cụ thể, không động vào ngưỡng tối thiểu, danh mục đã khóa hay tiền thiết yếu; (2) giãn thời hạn tới mốc có thể đạt nếu dòng tiền kỳ vọng dương; (3) rà soát thu chi. Mọi thay đổi phải được người dùng xác nhận. Việc thay ngân sách của các tháng tiếp theo **không được xóa hoặc giảm những khoản đã thực sự chi trong tháng hiện tại**.

**Vai trò AI:** Nút **Gemini gợi ý phương án** gọi tác vụ `adapt` với danh sách phương án đã được hệ thống tính và kiểm tra. Gemini có thể lựa chọn và giải thích nhưng không tự thay đổi số tiền, danh mục bị khóa hoặc thời hạn; khi Gemini chưa khả dụng, app trình bày gợi ý theo quy tắc và ghi rõ nguồn.

**Kịch bản tương lai:** Mục **Thử kịch bản có thêm chi phí bất thường** trên trang Tiết kiệm cho phép thử chi phí mỗi tháng và số tháng có thể phát sinh. Đây chỉ là kiểm tra độ nhạy; không ghi giao dịch, không tự thay đổi kế hoạch và không khẳng định dự báo tương lai.

**Ví dụ kiểm thử:** Sau khi duyệt kế hoạch 18 triệu đồng trong 8 tháng (đã có 2 triệu), phát sinh khoản chi bổ sung 650.000 ₫ không thể bù trong tháng hiện tại: dự báo còn 17.350.000 ₫, thiếu 650.000 ₫. Nếu còn 7 tháng tương lai, hệ thống kiểm tra phương án bù ít nhất 92.858 ₫/tháng **nếu** các giới hạn người dùng cho phép, hoặc giãn thành 9 tháng theo giả định tháng sau khôi phục ngân sách. Trong cả hai trường hợp người dùng phải xác nhận và kết quả vẫn không bảo đảm nếu xảy ra thêm khoản chi.

**Giới hạn bản demo:** Luồng mô phỏng ghi nhận phát sinh trong “tháng hiện tại” và giả định các tháng còn lại theo ngân sách đã duyệt. Chưa có dữ liệu giao dịch MoMo thực, đồng bộ lịch sử nhiều tháng liên tục, dự đoán đáng tin cậy các chi phí tương lai hoặc điều khiển gửi tiền thật. Do vậy, lời giải thích luôn dùng “dự kiến” thay cho bảo đảm đạt mục tiêu.


## Cập nhật giao diện: ngân sách từng tháng sau điều chỉnh (03/12/2026)

**Vấn đề:** Phiên bản trước mới hiển thị tổng tích lũy tháng 1–8. Người dùng không thấy từng danh mục chi của tháng 2–8 thay đổi ra sao sau khi phát sinh một giao dịch vượt ngân sách. Phiên bản này bổ sung bảng chi tiết tương ứng.

**Cách xem trong demo:**
1. Tạo và **duyệt kế hoạch** như bình thường. Trong **Mục tiêu**, bật thông báo chi tiêu rồi thử giao dịch mua sắm/y tế phát sinh.
2. Nếu một danh mục vượt ngân sách, phần **“Điều chỉnh khi có chi phí đột xuất”** hiển thị mức vượt, các danh mục linh hoạt có thể giảm để bù và **khoản tiết kiệm tháng này trước/sau điều chỉnh**. Chỉ bấm **Áp dụng cho tháng này** khi đồng ý. Các mục thiết yếu, bị khóa và mức chi tối thiểu đã xác nhận không bị tự cắt.
3. Nếu cuối kỳ vẫn thiếu tiền, phần **“Mục tiêu có nguy cơ trễ hạn”** hiển thị bảng **“Xem trước: ngân sách các tháng sau”** TRƯỚC khi chấp nhận phương án bù thiếu. Trong bảng, mỗi tháng có nhóm chi thiết yếu/khác, mua sắm, giải trí, đăng ký dịch vụ, tiền góp dự kiến và tổng tích lũy. Bấm **Chi tiết** để xem đủ 10 danh mục.
4. Bấm **“Bù thêm ... /tháng cho ... tháng tiếp theo”** để xác nhận. Mở **Tiết kiệm → Ngân sách các tháng sau khi điều chỉnh** hoặc **Mục tiêu → Xem ngân sách chi tiết từng tháng** để xem ngân sách sau khi áp dụng. Tháng hiện tại vẫn giữ chi phí đã phát sinh; các tháng sau dùng ngân sách đã duyệt mới.
5. Nếu không còn dư địa cắt chi linh hoạt, GoalWise đề xuất rà soát thu chi hoặc giãn thời hạn, thay vì tự rút tiền dự phòng hay giảm khoản thiết yếu.

**Công thức:** Tiết kiệm tháng i = Thu nhập đã duyệt – (Tổng danh mục chi dự kiến tháng i) – Dự phòng – Trả nợ. Tích lũy cuối tháng i = Tiền đã có + tổng khoản góp của tháng 1...i. Tháng 1 lấy mức **cao hơn giữa chi phí thực tế đã ghi nhận và ngân sách đã duyệt theo từng danh mục**. Tháng 2...N là **dự báo lặp ngân sách dự kiến**, chưa phải giao dịch thực tế; không dự đoán tăng/giảm giá theo từng tháng. Kết quả sẽ phải tính lại nếu có thêm giao dịch.

**Ví dụ kiểm thử có thể tái lập:** Kế hoạch mục tiêu 18.000.000 ₫ sau 8 tháng, có 2.000.000 ₫ ban đầu. Nếu phát sinh thêm 650.000 ₫ ở tháng hiện tại, dự kiến cuối tháng 8 chỉ 17.350.000 ₫. Giả sử các tháng sau còn dư địa cắt khoản mua sắm, có thể giảm từ 600.000 ₫ xuống **507.142 ₫ mỗi tháng ở tháng 2–8**. Khi người dùng xác nhận, dự kiến góp 2.092.858 ₫/tháng trong 7 tháng tiếp theo, đạt khoảng 18.000.006 ₫ vào cuối tháng 8. Đây là ví dụ trên dữ liệu giả lập, phụ thuộc mức chi tối thiểu đã xác nhận và giả định không có thêm phát sinh.

**Quan trọng:** Mã V13 chưa có hệ thống đồng bộ lịch sử giao dịch thật qua các tháng hoặc dự báo AI riêng cho từng tháng. Bảng tháng 2...N là **phân bổ ngân sách dự kiến theo quy tắc có kiểm chứng**, không phải khẳng định Gemini tự dự báo được chi tiêu tương lai. Gemini, nếu API online, có thể giải thích/lựa chọn những phương án đã được tính và xác minh; các thay đổi đều cần người dùng đồng ý.
