# GoalWise AI V13 — README mã nguồn (nhóm yofi)

**Cuộc thi:** Imagine the Future Workspace — *Human Centered. AI Powered*  
**Nhóm:** yofi  
**Chủ đề:** Trợ lý AI — quản lý ngân sách, lập kế hoạch tiết kiệm theo mục tiêu  
**Phiên bản nộp:** GoalWise V13 (Gemini API + cơ chế dự phòng bằng quy tắc)  
**Ứng dụng độc lập:** Lấy cảm hứng từ bảng màu MoMo, **không phải sản phẩm chính thức của MoMo**.

> Đây là nguyên mẫu fintech sử dụng dữ liệu giả lập. Chưa kết nối tài khoản MoMo, chưa nhận giao dịch thật từ ngân hàng và không tự chuyển tiền, gửi tiết kiệm hoặc mở tài khoản. Lãi suất tham khảo trong sản phẩm không phải báo giá thời gian thực.

## 1. Sản phẩm làm gì?

GoalWise AI giúp người dùng chuyển dữ liệu thu chi thành kế hoạch đạt mục tiêu tài chính, đồng thời thích ứng khi thu nhập, chi tiêu hoặc thời hạn thay đổi.

- **Financial snapshot:** tổng hợp giao dịch mẫu ba tháng, phân loại chi tiêu, loại chuyển khoản nội bộ, trừ hoàn tiền; ghi nhận thu nhập và khả năng tích lũy sau dự phòng.
- **Goal-driven planning:** tạo mục tiêu với giá hiện tại, số tiền đã tiết kiệm, thời hạn, nợ, dự phòng và giả định lạm phát.
- **Budget optimisation:** cho phép xác nhận mức chi tối thiểu ở các danh mục linh hoạt, khóa khoản cần giữ nguyên, xem đề xuất và phê duyệt kế hoạch.
- **Adaptive planning:** khi mục tiêu quá gấp, tính khoản thiếu và thời hạn dài hơn nếu tìm được phương án khả thi; có chế độ cân đối dòng tiền khi thu nhập không đủ.
- **Monitoring:** theo dõi chi tiêu giả lập, cảnh báo khi gần/vượt mức ngân sách; hỗ trợ đánh giá tác động đến mục tiêu.
- **Unexpected expenses:** mô phỏng chi phí y tế đột xuất và xem trước cách điều chuyển từ danh mục linh hoạt, có xác nhận trước khi áp dụng.
- **Savings & Bank Matcher:** dự phóng lộ trình tích lũy, so sánh các phương án gửi tiền và điều kiện rút trước hạn bằng dữ liệu tham khảo đã lưu.
- **Cash-flow PDF:** in báo cáo thu–chi qua trình duyệt bằng **Print → Save as PDF**, không xuất thông tin ngân hàng.

## 2. Hướng dẫn chạy sau khi giải nén ZIP

### 2.1. Xem nhanh, không cần cài đặt

1. Giải nén toàn bộ ZIP.
2. Mở tệp `index.html` bằng **Chrome** hoặc **Microsoft Edge**.
3. Chọn **Lập kế hoạch cùng AI** → xác nhận quyền sử dụng dữ liệu mô phỏng → nhập mục tiêu.
4. Ở chế độ mở trực tiếp tệp HTML, ứng dụng sử dụng **thuật toán/quy tắc offline**, không gọi Gemini API.

### 2.2. Chạy ứng dụng có máy chủ Python

Cần **Python 3.10+**, mở Terminal/PowerShell tại thư mục gốc chứa `app.py`, chạy:

```bash
python -m pip install -r requirements.txt
python app.py
```

Mở **http://127.0.0.1:8768** (hoặc cổng được cấu hình).

- **Windows:** có thể bấm `START_WINDOWS.bat` để cài phụ thuộc và chạy server.
- **macOS/Linux:** có thể chạy `bash START_MAC_LINUX.sh` sau khi cài Python.
- **Cần Gemini trực tuyến:** đặt `GEMINI_API_KEY` làm **biến môi trường của server trước khi chạy** (không nhập vào HTML hoặc commit lên GitHub). Biến `GEMINI_MODEL` được dùng để chọn model có sẵn và được tài khoản Google cấp quyền.
- **Không có key/AI lỗi:** giao diện, tính toán và phương án dự phòng vẫn chạy với quy tắc.

**Kiểm tra AI:** truy cập `/api/health` để xem cấu hình, `/api/ai-check` để kiểm tra model, rồi sử dụng nút **AI gợi ý mức chi** hoặc **Tạo đề xuất** trong ứng dụng. Phản hồi `ready: true` chỉ chứng minh đã có cấu hình key; **không bảo đảm Gemini tạo kết quả thành công**.

### 2.3. Chạy trên Render (hoặc máy chủ tương đương)

- **Build command:** `pip install -r requirements.txt`.
- **Start command:** `python app.py`.
- **Environment:** cấu hình `GEMINI_API_KEY` bí mật; tùy chọn `GEMINI_MODEL`, `GOALWISE_AI_MAX_CALLS_PER_HOUR`, `PORT`.
- Không cần AWS credentials, `boto3`, React hoặc npm cho phiên bản này.
- Với bản demo công khai, `GOALWISE_AI_MAX_CALLS_PER_HOUR` mặc định là **35** yêu cầu/giờ cho toàn server (giới hạn trong bộ nhớ; không thay thế xác thực/chống lạm dụng ở môi trường sản xuất).

**Các biến môi trường liên quan:** `GEMINI_API_KEY` (tùy chọn nhưng cần để suy luận AI trực tuyến), `GEMINI_MODEL` (model phù hợp tài khoản Google), `GOALWISE_AI_MAX_CALLS_PER_HOUR` (giới hạn yêu cầu), `PORT`/`GOALWISE_PORT` (cổng server; local mặc định 8768).

## 3. Công nghệ, thư viện mã nguồn mở và công cụ AI

| Hạng mục | Công nghệ / công cụ | Mục đích sử dụng |
|---|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript — `index.html` | Giao diện, đồ thị, tính toán dòng tiền, quản lý trạng thái, theo dõi, in PDF |
| Backend | Python 3.10+, `http.server.ThreadingHTTPServer` — `app.py` | Phục vụ giao diện, nhận yêu cầu, gọi Gemini an toàn phía server, kiểm tra đầu ra |
| Thư viện bên thứ ba | Python `requests>=2.31,<3` — `requirements.txt` | Gửi HTTP request tới Gemini REST API |
| Thư viện chuẩn | `json`, `os`, `pathlib`, `datetime`, `threading`, `time`, `re`, `urllib.parse`, `collections`, ... | Đọc dữ liệu, cấu hình server, xử lý request, rate-limit |
| AI vận hành | Google Gemini Generative Language REST API (khi cấu hình hợp lệ) | Gợi ý ngân sách, giải thích các điều chỉnh và rủi ro |
| Quy tắc dự phòng | Logic định lượng trong JavaScript/Python | Tính ngân sách và ràng buộc khi mô hình không khả dụng |
| Lưu trạng thái demo | Web browser `localStorage` | Lưu dữ liệu thử nghiệm trên thiết bị, không phải dữ liệu tài khoản thật |
| Dữ liệu tham khảo | JSON (`evidence.json`, `data/`) | Benchmark nghiên cứu, lãi suất snapshot có ngày |

**AI dùng trong quá trình phát triển:** Nhóm sử dụng ChatGPT (OpenAI) để thảo luận ý tưởng, soạn thảo, rà soát mã nguồn và tài liệu; Google Gemini là mô hình được tích hợp qua API ở runtime khi có cấu hình phù hợp. AWS Bedrock/Kiro từng được nghiên cứu nhưng **không phải backend AI vận hành của V13 Gemini**. Không có thư viện frontend tải từ CDN bắt buộc để khởi chạy giao diện.

## 4. AI tham gia ở đâu — và đâu là thuật toán?

| Tác vụ | Gemini có thể làm khi online | Ràng buộc / hoạt động bằng công thức |
|---|---|---|
| `floors` | Gợi ý mức chi tối thiểu cho **Mua sắm, Giải trí, Đăng ký dịch vụ** | Phải hợp lệ và được người dùng xác nhận |
| `budget` | Đề xuất phân bổ ngân sách, giải thích từng mục | Không cắt mục thiết yếu/đã khóa; kiểm tra số tiền và tổng giảm |
| `alert` | Phân tích rủi ro của giao dịch mới | Phát hiện ngưỡng 75%/ngưỡng người dùng đặt/vượt 100% chạy bằng quy tắc |
| `bank` | Chọn/giải thích một phương án trong tập ứng viên được cung cấp | Không tạo tên ngân hàng, tỷ lệ lãi, thời hạn hoặc điều kiện mới |
| `adapt` | Chọn, giải thích phương án thích ứng từ các lựa chọn được tính trước | Dòng tiền, thời hạn, phần điều chuyển và giới hạn đều do phép tính kiểm chứng |

**Các chức năng không cần mô hình AI:** tổng hợp giao dịch, tính khoản cần tích lũy/tháng, dòng tiền sau nợ/dự phòng, kiểm tra tính khả thi, tìm thời hạn đề xuất, tính tiền chuyển ngân sách, xuất báo cáo PDF và lưu trạng thái demo.

**Cơ chế an toàn:** API được gọi phía server; `GEMINI_API_KEY` không chuyển đến trình duyệt. Backend kiểm tra cấu trúc đầu ra và giới hạn trước khi sử dụng. Nếu Gemini lỗi hoặc trả đề xuất không hợp lệ, ứng dụng chuyển sang quy tắc offline. Mọi phương án ngân sách đều cần sự phê duyệt của người dùng trước khi áp dụng.

## 5. Backend API và kiểm tra kỹ thuật

- `GET /api/health`: trả trạng thái cấu hình AI, nhà cung cấp, phiên bản/model; **không gọi Google API**.
- `GET /api/ai-check`: kiểm tra quyền truy cập model (không sinh nội dung).
- `GET /api/models-check`: hỗ trợ kiểm tra model theo triển khai server.
- `POST /api/ai`: nhận `task` và `payload` chứa dữ liệu giả lập; trả lời sau khi được kiểm tra.

Để chứng minh AI thực sự hoạt động, phải quan sát phản hồi từ model khi dùng nút trong ứng dụng. Đừng gọi kết quả chạy bằng quy tắc là nội dung do Gemini sinh.

## 6. Kịch bản kiểm thử dành cho giám khảo

**A. Kế hoạch có thể thực hiện:** mở ứng dụng → đồng ý dùng dữ liệu → xem Tổng quan → đặt mục tiêu laptop 18 triệu, đã có 2 triệu, thời hạn 8 tháng → xác nhận mức chi tối thiểu → **Tạo đề xuất** → xem lý do/khóa khoản chi → **Áp dụng kế hoạch**.

**B. Thời hạn quá gấp:** sửa thời hạn từ 8 tháng xuống 2 tháng → tạo đề xuất lại. Ứng dụng hiển thị phần thiếu; nếu có thời hạn thay thế khả thi trong tối đa 120 tháng, hiển thị phương án kéo dài thời hạn. Nếu dòng tiền không đủ, ứng dụng vẫn cho theo dõi **kế hoạch cân đối** và tạm hoãn gợi ý gửi tiết kiệm.

**C. Thông báo vượt chi:** sau khi duyệt kế hoạch → bật thông báo → thử **Mua sắm +200.000 ₫** hoặc thêm giao dịch mô phỏng từ Chế độ Demo → kiểm tra cảnh báo và tác động tới mục tiêu.

**D. Y tế đột xuất:** trong màn hình theo dõi, bật mô phỏng và bấm **Y tế đột xuất +500.000 ₫** (nếu nút có trên bản triển khai) → xem phần điều chuyển dự kiến từ những khoản linh hoạt còn dư → **Áp dụng cho tháng này** hoặc từ chối. Chi y tế phát sinh thực tế vẫn được ghi nhận; phê duyệt điều chuyển là thao tác riêng, không tự áp dụng.

**E. Thu nhập thấp:** Chế độ Demo → cập nhật thu nhập xuống 2 triệu/tháng → lập lại kế hoạch; nếu thâm hụt, hệ thống ưu tiên **Rà soát thu chi**, không ép mở khoản tiền gửi.

**F. Báo cáo:** mở Kế hoạch hoặc Mục tiêu → **Xuất báo cáo thu–chi (PDF)** → trong hộp thoại in của trình duyệt chọn **Save as PDF**. Báo cáo không chứa dữ liệu đăng nhập, tên tài khoản hay bảng lãi ngân hàng.

Các kịch bản dùng **dữ liệu giả định**; kết quả phụ thuộc số tiền, khóa chi tiêu, ngưỡng, trạng thái AI và bản frontend thực tế.

## 7. Tài sản, dữ liệu có sẵn và nguồn tham khảo

| Tài sản/dữ liệu | Vị trí | Nguồn / ghi chú |
|---|---|---|
| Giao diện/đồ họa/logo chữ | `index.html` | Tự xây dựng bằng HTML/CSS/JS, phong cách màu lấy cảm hứng từ MoMo |
| Hồ sơ Minh Anh, giao dịch 3 tháng | Dữ liệu tạo mẫu trong `index.html` | **Synthetic**, không phải giao dịch MoMo thật |
| CPI, SCOLI và tham chiếu mức sống | `evidence.json`, `data/evidence.json` | Nguồn thống kê lịch sử, **không** phải mức sống tối thiểu cá nhân/giá cấp quận |
| Lãi suất tiền gửi/điều kiện gửi | `data/rates.json` và dữ liệu nhúng Bank Matcher | Snapshot có thời điểm; không tự cập nhật trực tuyến |
| Bank Matcher V8 | Mã nhúng trong `index.html` | Giao diện/logic so sánh, không thực hiện gửi tiền |
| Mã nguồn cũ để đối chiếu | `legacy/` | Tham khảo phiên bản trước; không phải entrypoint V13 |
| Nguồn bên ngoài | URL ghi trong JSON và mục **Cơ sở đề xuất và giới hạn dữ liệu** | Tổng cục Thống kê, CFPB, SEC, NIST, quy định rút trước hạn, nguồn ngân hàng |

Các nghiên cứu và số liệu dẫn nguồn trong ứng dụng chỉ mang tính ngữ cảnh hoặc minh họa; không bảo đảm lãi suất hiện hành hay tác động thực tế của GoalWise.

## 8. Danh sách tệp trong ZIP

```text
README.md                      HƯỚNG DẪN DUY NHẤT: sử dụng, chạy, công nghệ, AI và dữ liệu
index.html                     Frontend V13 và Bank Matcher V8 nhúng
app.py                         Backend Python / Gemini REST API
requirements.txt               Python dependency
build.py                       Kiểm tra bundle V13, tránh ghi đè giao diện bằng phiên bản cũ
START_WINDOWS.bat              Bộ khởi động Windows
START_MAC_LINUX.sh             Bộ khởi động macOS/Linux
evidence.json                  Dữ liệu nghiên cứu và URL nguồn
data/evidence.json             Dữ liệu tham chiếu bổ sung
data/rates.json                Dữ liệu lãi suất minh họa
legacy/goalwise-before-v13.*   Mã nguồn trước V13 để đối chiếu
.gitignore                     Loại bỏ .env, virtualenv, Python cache
```

## 9. Kiểm thử và giới hạn công bố

**Các kiểm tra được ghi lại trong tài liệu gốc của dự án:** Python backend được kiểm tra biên dịch, JavaScript được phân tích cú pháp, một số quy trình trình duyệt được kiểm thử (đồng ý → mục tiêu → ngân sách → theo dõi → tiết kiệm), xuất PDF được kiểm tra và có kiểm thử giả lập phản hồi Gemini. Đây là ghi nhận từ dự án, **không phải xác nhận rằng dịch vụ AI tại máy giám khảo đã chạy thành công**.

**Giới hạn quan trọng:**
- Không kết nối MoMo thật, không thực hiện chuyển khoản hoặc gửi tiết kiệm.
- Mọi giao dịch, cảnh báo và hồ sơ người dùng trong demo là **mô phỏng**.
- Mô hình AI thực tế phụ thuộc key, quota, quyền model, server và kết nối mạng; chế độ offline dùng quy tắc.
- Lãi suất/ngân hàng là minh họa có ngày, cần xác minh trực tiếp trước khi quyết định tài chính.
- Không đưa API key, file `.env`, mật khẩu, OTP hoặc thông tin người dùng thật vào ZIP.
- Bản demo công khai cần xác thực, quota và kiểm soát chi phí mạnh hơn nếu mở rộng thành sản phẩm thật.

**Tóm tắt quy trình:** Giải nén → đọc `README.md` → cài phụ thuộc nếu muốn chạy server → mở trình duyệt → đồng ý dữ liệu → tạo mục tiêu → xác nhận ngưỡng → tạo đề xuất → phê duyệt → theo dõi → tiết kiệm → xuất PDF.
