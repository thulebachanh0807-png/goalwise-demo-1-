# GoalWise AI V13 — README nộp Ban tổ chức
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
README.md                 Tài liệu kỹ thuật V13 đầy đủ (tiếng Anh + phụ lục BTC)
README_BTC.md             Tài liệu giải thích kỹ thuật để nộp BTC (tệp này)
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
