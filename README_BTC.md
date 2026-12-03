# GOALWISE AI V13 — yofi
## Mã nguồn nộp BTC | MoMo x AWS “Imagine the Future Workspace” | 03/12/2026

**Tên sản phẩm:** GoalWise AI V13  
**Nhóm:** yofi  
**Link demo online:** https://goalwise-yofi-demo.onrender.com/  
**Loại sản phẩm:** AI Assistant / Personal Financial Budgeting & Savings (bản nguyên mẫu độc lập).

> **Phạm vi:** Đây là bản demo nghiên cứu/sản phẩm nguyên mẫu, **không phải tính năng chính thức của MoMo**. Không có kết nối lịch sử giao dịch MoMo thật, không chuyển tiền, không mở tài khoản hoặc gửi tiết kiệm thật. Toàn bộ hồ sơ mẫu, giao dịch mô phỏng và số dư ví dụ đều là dữ liệu giả lập. Không nhập OTP, mật khẩu, số tài khoản, API key hay thông tin tài chính cá nhân thật vào trang demo.

---

## 1. Giám khảo truy cập và thử nhanh

**Không cần cài đặt, không cần tài khoản đăng nhập hoặc API key:** mở https://goalwise-yofi-demo.onrender.com/ trên Chrome, Edge hoặc trình duyệt hiện đại. Nếu máy chủ vừa ngủ/khởi động, tải lại trang khi kết nối ổn định.

1. Ở trang đầu, chọn **“Lập kế hoạch cùng AI”**, đánh dấu **đồng ý sử dụng dữ liệu demo**, rồi bấm **“Tiếp tục”**. Đây là quyền đối với dữ liệu mô phỏng.
2. Xem **“Bức tranh tài chính”**; ví dụ mẫu: thu nhập **9.000.000đ/tháng**, chi tiêu **7.800.000đ/tháng**, dự phòng **300.000đ/tháng**, còn khoảng **900.000đ/tháng**.
3. Chọn **“Tạo mục tiêu”**: laptop **18.000.000đ**, đã có **2.000.000đ**, thời hạn **8 tháng**. Sau khi xem phần tham chiếu CPI, bấm **“Tiếp tục tối ưu ngân sách”**.
4. Xác nhận mức chi tối thiểu của các khoản linh hoạt **Mua sắm / Giải trí / Đăng ký dịch vụ**, rồi **“Tạo đề xuất”**. Xem giải thích, khóa danh mục muốn giữ và chọn **“Áp dụng kế hoạch”** khi đồng ý.
5. Vào **“Mục tiêu”**, bật **“Bật thông báo chi tiêu tự động (mô phỏng)”** và thử **“Mua sắm +200.000 ₫”**. Theo dõi cảnh báo và phương án điều chỉnh nếu còn ngân sách linh hoạt.
6. Nếu có chi phí ngoài dự kiến, xem phần **“Điều chỉnh khi có chi phí đột xuất”**; GoalWise có thể đề xuất bù từ danh mục linh hoạt khác **trong tháng này**. Nếu mục tiêu cuối kỳ còn thiếu, hệ thống hiển thị **bảng xem trước phân bổ ngân sách từng tháng tiếp theo**, nút **“Chi tiết”** và lựa chọn bù thiếu / giãn hạn. Người dùng xác nhận trước khi áp dụng.
7. Vào **“Tiết kiệm”** để xem số tiền dự kiến tích lũy qua từng tháng, rồi chọn **“Chọn thời điểm gửi và so sánh ngân hàng”**. Nhập số tiền và thời điểm gửi, chọn ưu tiên lãi suất / rút linh hoạt / không mở thêm tài khoản; xem các lựa chọn, kỳ hạn, điều kiện rút trước hạn và mức gửi tối thiểu nếu dữ liệu có sẵn.
8. Bản thu–chi có thể xuất qua **“Xuất báo cáo thu–chi (PDF)”** → hộp thoại trình duyệt → **Save as PDF**. Tại thanh trên cùng vào **“Chế độ Demo” → “Đặt lại dữ liệu”** để bắt đầu lại; mục **“Thu hồi đồng ý”** nằm cùng màn hình. Sau khi đặt lại, cần đồng ý dữ liệu demo lần nữa.

**Hướng dẫn A4 dành cho BTC** được nộp **thành một file PDF riêng**, không nằm trong ZIP source code. Pitch deck và video cũng nộp riêng.

## 2. Cấu trúc source code trong ZIP

~~~text
GoalWise_AI_V13_yofi_BTC/
├── README.md                     ← TÀI LIỆU DUY NHẤT: hướng dẫn + công nghệ + dữ liệu
├── index.html                    ← UI HTML/CSS/JavaScript, tính toán, ngân sách, cảnh báo, Bank Matcher
├── app.py                        ← Python HTTP server, Gemini REST, API và xác minh câu trả lời AI
├── market_context.py             ← Đọc bối cảnh CPI chính thức và cache 6 giờ
├── market_context.json           ← Snapshot CPI có nguồn và ngày tham chiếu
├── evidence.json                 ← Nguồn nghiên cứu tham chiếu cho backend/frontend
├── data/
│   ├── evidence.json             ← Dữ liệu/bảng nghiên cứu tham chiếu có nguồn
│   └── rates.json                ← Bảng lãi suất NGÂN HÀNG THAM KHẢO, snapshot 25/11/2026
├── requirements.txt              ← Phụ thuộc Python (requests)
├── START_WINDOWS.bat             ← Chạy server trên Windows
├── START_MAC_LINUX.sh            ← Chạy server trên macOS/Linux
└── tests/
    └── test_smoke.py             ← Kiểm tra file, JSON, code syntax và API health
~~~

Các bản **legacy trước V13**, file thiết kế/slide/PDF và hướng dẫn V7 đã cũ **không có trong ZIP** để tránh nhầm với sản phẩm nộp cuối. Đây là các file thực thi cùng dữ liệu phục vụ phiên bản hiện tại.

## 3. Chạy trên máy (Windows / macOS / Linux)

### Cách A — Chạy không cần AI API key (offline)

Giải nén ZIP, mở **index.html** bằng Chrome/Edge. Giao diện, tính toán cơ bản, gợi ý theo quy tắc và dữ liệu demo vẫn dùng được. Kết nối API Gemini, bối cảnh CPI từ máy chủ và các endpoint HTTP **không có** khi mở trực tiếp file.

### Cách B — Chạy đầy đủ backend (khuyến nghị để giám khảo thử)

**Yêu cầu:** Python **3.10 trở lên** và Internet để cài thư viện, nếu cần gọi Gemini.

**Windows:** giải nén, nhấp đúp `START_WINDOWS.bat`. Script cài phụ thuộc từ `requirements.txt`, sau đó mở địa chỉ **http://127.0.0.1:8768/** bằng Chrome/Edge.

**macOS/Linux:** tại thư mục giải nén:

~~~bash
python3 -m pip install -r requirements.txt
python3 app.py
~~~

Sau đó mở **http://127.0.0.1:8768/**. Có thể chạy `bash START_MAC_LINUX.sh` nếu hệ điều hành hỗ trợ.

**Kiểm tra nhanh server:** http://127.0.0.1:8768/api/health . Endpoint trả thông tin ứng dụng, trạng thái cấu hình AI và model; **AI ready chỉ chứng minh đã có cấu hình key, không chứng minh Gemini trả lời thành công**.

### Cách C — Bật Gemini thật (tùy chọn)

Bản demo **không bắt buộc** có AI API key để chạy được. Nếu muốn thử suy luận thực qua backend, thiết lập biến môi trường **GEMINI_API_KEY** trên máy/server, KHÔNG ghi key vào `index.html` hoặc README.

**Windows PowerShell** (giá trị tự điền vào phiên riêng, không gửi cho BTC):

~~~powershell
$env:GEMINI_API_KEY = "<KEY_TU_GOOGLE_AI_STUDIO>"
$env:GEMINI_MODEL = "gemini-2.5-flash-lite"
python app.py
~~~

**macOS / Linux:**

~~~bash
export GEMINI_API_KEY="<KEY_TU_GOOGLE_AI_STUDIO>"
export GEMINI_MODEL="gemini-2.5-flash-lite"
python3 app.py
~~~

Model là cấu hình **tùy quyền truy cập của tài khoản và khu vực**; tên model chỉ là ví dụ, không bảo đảm quota/availability. Kiểm tra **/api/ai-check** trước khi thử. Khi không có quyền, hết quota, lỗi mạng hoặc model phản hồi không hợp lệ, app có **fallback theo quy tắc**, không giả vờ có phản hồi Gemini.

### Triển khai online / Render

- Kết nối repo vào Render Web Service.
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `python app.py`
- Nếu sử dụng AI online: đặt `GEMINI_API_KEY` dưới dạng **Secret Environment Variable** của dịch vụ. `GEMINI_MODEL` tùy chọn.
- API: **GET /api/health**, **GET /api/ai-check**, **GET /api/market-context**, **POST /api/ai** (các tác vụ được backend kiểm tra).
- Đừng đưa key thật vào GitHub hoặc source ZIP. Không có AWS credential bắt buộc cho phiên bản này.

## 4. Kiến trúc, engine và vai trò của AI

| Thành phần | Có làm gì? | Cách hoạt động thực tế |
|---|---|---|
| Giao diện / tương tác | Lập mục tiêu, xem thu–chi, duyệt, theo dõi, so sánh tiết kiệm | HTML/CSS/JavaScript thuần trong `index.html`; giao diện tiếng Việt; có responsive |
| Finance & Budget Engine | Tính số dư, khoảng thiếu, số phải góp, ngưỡng chi, mức có thể giảm | **Phép tính và ràng buộc xác định (deterministic)**, chạy được không cần Gemini |
| Goal-Driven Optimisation | Gợi ý điều chỉnh Mua sắm/Giải trí/Đăng ký trong mức người dùng cho phép | Không tự giảm chi thiết yếu, khoản bị khóa, quỹ dự phòng hoặc dưới mức tối thiểu đã xác nhận |
| Alerts & Adaptive Planning | Cảnh báo vượt ngân sách, cân đối trong tháng, phân bổ khoản thiếu cho các tháng sau, kịch bản giãn hạn | Khoản chi mới được ghi nhận ngay; **ngân sách chỉ được thay khi người dùng xác nhận** |
| Monthly Projection | Bảng chi theo danh mục của từng tháng và tích lũy cuối kỳ | Các tháng sau là **ngân sách dự kiến theo giả định**, không phải giao dịch đã xảy ra hay dự báo AI chắc chắn |
| V8 Bank Matcher | So sánh phương án lãi suất / tính linh hoạt / rút sớm / giữ ngân hàng hiện tại | Dữ liệu **snapshot tham khảo**, kiểm tra điều kiện bằng quy tắc, không có kết nối gửi tiền thật |
| Gemini AI (khi có key + mạng + quota) | Gợi ý mức sàn linh hoạt, giải thích điều chỉnh, phân tích cảnh báo, chọn/giải thích phương án hợp lệ | Gọi Google Gemini **REST API từ `app.py`**. Kết quả bị giới hạn bởi dữ liệu và kiểm tra hợp lệ; không tự quyết định thay người dùng |
| Offline fallback | Demo vẫn hoạt động khi Gemini chưa kết nối | Các tính toán và hướng dẫn theo quy tắc, không được mô tả là phản hồi AI trực tuyến |
| CPI Context | Hiển thị thông tin CPI có ngày và nguồn | `market_context.py` đọc nguồn công khai và dùng cache; fallback snapshot nếu nguồn không truy cập/không phân tích chắc chắn |

**Chuỗi trách nhiệm:** Người dùng cung cấp dữ liệu demo → engine tính khả năng chi trả → AI (nếu khả dụng) giải thích hoặc chọn trong phương án hợp lệ → engine kiểm tra lại các giới hạn → người dùng **phê duyệt**.

## 5. Dữ liệu, tài sản, thư viện và nguồn

- **Hồ sơ và giao dịch mô phỏng:** Bộ giao dịch lịch sử 3 tháng được đóng trong ứng dụng. Không dùng dữ liệu giao dịch thật của người dùng.
- **Lãi suất ngân hàng:** `data/rates.json` và phần bảng tham khảo trong `index.html`, có ngày **25/11/2026**; nguồn tham chiếu [MoMo Gửi Tiết Kiệm Online](https://www.momo.vn/tai-chinh/gui-tiet-kiem), cùng các trang ngân hàng và quy định rút trước hạn được dẫn trong ứng dụng. **Không phải báo giá tức thời**; số gửi tối thiểu/điều kiện có thể khác tùy ngân hàng và sản phẩm.
- **CPI:** `market_context.json` ghi CPI bình quân **4,57%** cho 10 tháng 2026 so với cùng kỳ, nguồn NSO, công bố **03/11/2026**. **Là quan sát lịch sử, không phải lạm phát tương lai hoặc dự báo giá laptop.** Bộ cập nhật có thể thất bại và quay lại snapshot.
- **SCOLI & chi tiêu bình quân:** tham chiếu dữ liệu NSO trong `evidence.json` và `data/evidence.json`; không diễn giải chi tiêu trung bình thành chi phí sống tối thiểu của mọi cá nhân.
- **Nguồn phương pháp tham khảo:** CFPB “Your Money, Your Goals”; SEC Savings Goal Calculator; NIST AI Risk Management Framework (xem URL cụ thể trong JSON).
- **Tài sản / giao diện:** Màu hồng theo tinh thần ứng dụng MoMo cho concept thử nghiệm; **không sử dụng logo độc quyền được cấp phép của MoMo** trong mã nguồn; giao diện chủ yếu sử dụng CSS, ký tự/biểu tượng và bố cục do nhóm phát triển. Không có ảnh người dùng, font thương mại hay bộ ảnh bản quyền đính kèm. Không có tài nguyên media bắt buộc để chạy.
- **Ngôn ngữ / framework:** HTML5, CSS3, Vanilla JavaScript, Python 3 `http.server.ThreadingHTTPServer`, Python standard library. **Không cần React, Node.js, AWS SDK hay Docker để chạy ứng dụng.**
- **Thư viện bên thứ ba:** Python `requests>=2.31,<3`, dùng để gọi Google API / nguồn CPI; thông tin phiên bản tại `requirements.txt`. Node.js chỉ dùng ở công đoạn kiểm tra cú pháp JavaScript khi có, **không phải runtime frontend**.
- **AI & hạ tầng:** Google Gemini API REST qua backend; Render làm môi trường deploy web. AWS Bedrock/AgentCore và Kiro đã từng được nhóm tìm hiểu trong quá trình phát triển, **không phải runtime tích hợp trong phiên bản ZIP này**. README không tuyên bố đã dùng AWS để chạy V13.

## 6. An toàn, ràng buộc & hạn chế

1. **Không chứa API key/secret thật**. Gemini key chỉ ở **server environment**. Không gọi Gemini trực tiếp bằng key từ JavaScript trình duyệt.
2. **Không kết nối MoMo thật**: các giao dịch “Mua sắm +200.000 ₫”, “Y tế +500.000 ₫” và thu nhập là dữ liệu synthetic; không truy cập tài khoản ngân hàng hay thông tin riêng tư.
3. **Không tự động áp dụng** thay đổi ngân sách của người dùng; danh mục thiết yếu, bị khóa, mức sàn đã duyệt và quỹ dự phòng được bảo vệ theo các quy tắc trong mã.
4. **Không bảo đảm mục tiêu đạt đúng hạn** nếu có chi phí/thu nhập bất ngờ khác. Bảng nhiều tháng là mô phỏng độ nhạy, phải tính lại khi dữ liệu thay đổi.
5. **Lãi suất không cập nhật realtime**, không có chứng thực sản phẩm ngân hàng, không mở sổ hay thực hiện giao dịch.
6. Trạng thái `Offline` nghĩa là AI API không sẵn sàng; phần quy tắc vẫn dùng được. Khi có Gemini, kết quả không thay thế tư vấn tài chính cá nhân.
7. Bản demo công khai chưa có đăng nhập, bảo mật tài khoản, kiểm toán, kiểm soát truy cập hay hạ tầng sản xuất; backend có chặn số lượng gọi AI đơn giản trong bộ nhớ, không phải giải pháp production.

## 7. Kiểm thử / xác minh gói source

Trong thư mục sau khi giải nén:

~~~bash
python -m unittest discover -s tests -v
python -m py_compile app.py market_context.py
~~~

**Nếu có Node.js** (chỉ để kiểm tra cú pháp, không cần để chạy demo), có thể tách nội dung thẻ `<script>` ở `index.html` và dùng `node --check`. CI đóng ZIP của nhóm chạy kiểm tra cú pháp tự động.

**Luồng kiểm thử thủ công**: đồng ý dữ liệu → lập mục tiêu 18m/8 tháng → xác nhận mức chi → duyệt → cảnh báo mua sắm → chi phí ngoài dự kiến và đề xuất bù → xem bảng ngân sách tháng 1–8 → xem Bank Matcher → xuất PDF → reset. Kiểm tra thêm nhập thu nhập 2m, thời hạn quá ngắn, khóa danh mục và Gemini offline.

Các lần kiểm thử tự động chỉ xác nhận **mã, dữ liệu, cấu trúc và endpoint có phản hồi**; chúng không chứng minh Gemini live hoặc deployment Render hoạt động mọi thời điểm. Giám khảo có thể thử thực tế tại link ở đầu tài liệu.

## 8. Lỗi thường gặp

| Vấn đề | Cách khắc phục |
|---|---|
| Không bấm được **Tạo đề xuất** | Nhập mức chi tối thiểu hợp lệ cho 3 danh mục; **tích lại ô xác nhận** sau khi sửa |
| Không vào được Tiết kiệm | Duyệt kế hoạch khả thi; nếu dòng tiền âm, mở **Rà soát thu chi** |
| Không nhận thông báo | Vào Mục tiêu bật cảnh báo, tạo giao dịch đủ lớn, xem chuông |
| Không thấy ngân sách các tháng sau | Xem bảng dự kiến trong Tiết kiệm; bảng xem trước điều chỉnh chỉ xuất hiện khi thiếu hụt và có phương án hợp lệ |
| Không giảm được khoản chi | Mục bị khóa, chạm mức tối thiểu hoặc đã chi quá ngưỡng; cân nhắc giãn hạn |
| Không có phương án ngân hàng | Chọn số tiền > 0 không vượt vốn dự kiến; kiểm tra kỳ hạn, ngân hàng hiện tại nếu không muốn mở thêm tài khoản |
| Gemini Offline | Chạy fallback theo quy tắc; nếu muốn AI thật, kiểm tra cấu hình server, /api/ai-check, quota/model |
| Muốn xóa thao tác thử | **Chế độ Demo → Đặt lại dữ liệu**, xác nhận; cần đồng ý dữ liệu demo lại |
| Website load chậm | Kiểm tra kết nối và tải lại; Render có thể đang khởi động |

## 9. Checklist dành cho BTC

- [x] Mã nguồn frontend, backend và dataset phục vụ demo có trong ZIP.
- [x] README.md **duy nhất** có hướng dẫn chạy, kiến trúc, công nghệ, thư viện/tài sản, công cụ AI, nguồn dữ liệu, giới hạn và kiểm thử.
- [x] Có chế độ không cần API key; có hướng dẫn cấu hình AI tùy chọn.
- [x] Không đóng gói secret/API key thật hoặc dữ liệu người dùng thật.
- [x] Có thể mở bằng trình duyệt và chạy local bằng Python.
- [ ] **Giám khảo/người nộp cần xác minh** link Render online và Gemini API hoạt động tại thời điểm nộp (không thể kết luận chỉ từ source).
- [ ] PDF hướng dẫn tối đa 1 trang, slide PDF tối đa 10 trang và video MP4 tối đa 3 phút được nộp **riêng** theo cổng BTC.

**Liên hệ/tài khoản demo:** Không cần tài khoản demo. Mọi quyết định trong prototype đều do người dùng tự phê duyệt.

---

© 2026 yofi — GoalWise AI V13, bản nguyên mẫu phục vụ cuộc thi. Các tên ngân hàng và MoMo được dùng nhằm mô tả bối cảnh tham khảo, không hàm ý hợp tác hoặc bảo chứng.
