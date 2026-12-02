# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank
## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả và trường hợp biên |
|---|---|---|
| Lưu tiền và lãi | Chuỗi tiền nguyên 1.000.000–10.000.000.000 đồng và lãi 0–20%/năm, tối đa hai chữ số thập phân | Lưu cả hai giá trị và in xác nhận. Nếu sai, báo lỗi theo parse_money hoặc parse_rate và giữ cấu hình cũ. |
| Số dư sau n tháng | n nguyên từ 1 đến 600 | In số dư sau n tháng. Sai báo Lỗi: Số tháng phải là số nguyên từ 1 đến 600. |
| Đạt mục tiêu | Số tiền mục tiêu | In số tháng cần thiết, kể cả 0 nếu đã đạt. Nếu lãi tháng bằng 0 và chưa đạt, báo Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu. Nếu vượt giới hạn, báo Lỗi: Cần hơn 600 tháng để đạt mục tiêu. |
| Số dư cuối năm | Số năm nguyên từ 1 đến 50 | In từng năm và số dư cuối năm. Sai báo Lỗi: Số năm phải là số nguyên từ 1 đến 50. |
| Thoát hoặc nhập sai menu | Lựa chọn | Mục 5 in lời chào Techcombank. Lựa chọn sai báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Nếu chưa lưu tiền gửi và lãi suất, mục 2–4 báo Chưa nhập tiền gửi và lãi suất (chức năng 1).

## 2. Luồng chương trình

Khởi tạo cấu hình trống rồi lặp menu. Mục 1 đọc và kiểm tra cả hai giá trị trước khi lưu. Mục 2–4 chỉ xử lý nếu đã có cấu hình. Sau khi gọi hàm nghiệp vụ, chương trình định dạng kết quả bằng money. Nếu có ValueError, in Lỗi kèm thông báo rồi quay về menu.

## 3. Ba hàm đệ quy

| Hàm | Cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | Còn 0 tháng thì trả số dư hiện tại | Tính lãi tháng bằng số nguyên, cộng vào số dư và giảm số tháng còn lại | Số tháng còn lại sẽ về 0, kể cả khi lãi bằng 0 |
| months_to_reach | Đạt mục tiêu thì trả số tháng đã đi. Nếu số dư đứng yên hoặc tới tháng 600 mà chưa đạt thì báo lỗi. | Cộng lãi tháng rồi tăng số tháng đã đi | Dừng khi đạt, không tăng được hoặc chạm giới hạn |
| yearly_table | Còn 0 năm thì trả danh sách rỗng | Gọi balance_after cho 12 tháng, ghép số dư đó với bảng các năm sau | Mỗi lời gọi giảm số năm còn lại |

Ví dụ gửi 100.000.000 đồng, lãi 650 điểm cơ bản. Tháng đầu lãi 541.666 đồng, nên tháng sau bắt đầu từ 100.541.666 đồng. Sau 12 tháng số dư là 106.697.178 đồng.

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Từ tháng 0 đến tháng 600 có tối đa 601 khung của months_to_reach. Hàm kiểm tra đạt mục tiêu trước khi kiểm tra giới hạn, nên đạt đúng tháng 600 vẫn hợp lệ. Nếu chưa đạt, hàm báo lỗi ngay trong khung tháng 600. Độ sâu này nằm dưới giới hạn phổ biến 1.000 khung khi chạy từ CLI với cấu hình mặc định. Kiểm tra lãi bằng 0 giúp dừng sớm khi số dư đã đứng yên.
