# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả và trường hợp biên |
|---|---|---|
| Xem gần nhất | Số nguyên dương k | In tối đa k lượt, mới nhất trước, dạng `<i>. <HH:MM> \| <mã thẻ>`. Nếu k vượt số lượt, in hết. Giá trị sai báo `Lỗi: Số lượt phải là số nguyên dương`. |
| Ghi lượt mới | Mã thẻ VT và 4 chữ số, giờ HH:MM | Thêm cuối nhật ký và báo mã, giờ, tổng lượt. Mã sai báo `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`. Giờ sai báo `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`. Giờ lùi báo `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)`. Giờ bằng nhau được chấp nhận. |
| Tra cứu thẻ | Mã thẻ dạng chuỗi | In số lượt của thẻ, không phân biệt hoa thường. Thẻ chưa quẹt có 0 lượt. |
| Tra cứu giờ | Chọn mục 2 | In giờ đông nhất và số lượt. Nếu hòa, lấy giờ sớm hơn. Nếu rỗng, báo `Nhật ký đang trống.`. |
| Đo hiệu năng | Chọn mục 4 | In thời gian mỗi thao tác và tỉ lệ với kích thước trước đó. |
| Thoát và mục sai | Lựa chọn menu | Mục 5 in `Đã lưu nhật ký. Tạm biệt!`. Menu phụ sai in `Lựa chọn không hợp lệ.`. Menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. |

## 2. Luồng chương trình

Nạp nhật ký mẫu rồi lặp menu chính. Mỗi lựa chọn gọi một thao tác tương ứng. Dữ liệu nhập sai được báo ngay rồi quay về menu. Chỉ thêm lượt mới sau khi mã và giờ hợp lệ. Khi tra cứu giờ, chia số phút cho 60 và tăng bộ đếm ở một trong 24 khung giờ. Duyệt các khung giờ từ sớm đến muộn để chọn giờ đông nhất. Mục 5 kết thúc chương trình.

## 3. Big-O

Gọi n là số lượt và m = min(k, n).

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem k lượt | O(m) | O(m) tính cả kết quả | Đọc từ cuối và tạo danh sách gồm m lượt. |
| Ghi một lượt | O(1) khấu hao, O(n) ở lần mở rộng list | O(1) cho dữ liệu làm việc | Chỉ so với lượt cuối và append một lượt. |
| Đếm theo thẻ | O(n) | O(1) | Duyệt mỗi lượt một lần và giữ số đếm. |
| Giờ đông nhất | O(n) | O(1) | Duyệt nhật ký một lần và dùng đúng 24 bộ đếm. |

## 4. Số đo trên máy

Python 3.14.5, Windows, AMD Ryzen 5 5500U. Dữ liệu giả lập được tạo trước phép đo. Mỗi ô là thời gian trung bình một lời gọi sau 10 lần chạy bằng timeit.

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | 2,02 | 1,41 |
| 40.000 | 4,09 (×2,0) | 2,79 (×2,0) |
| 80.000 | 9,63 (×2,4) | 6,10 (×2,2) |

Khi dữ liệu gấp đôi, hai cột tăng gần gấp đôi, phù hợp với việc duyệt tuyến tính. Một phép đo có thể chịu ảnh hưởng của tải máy và bộ nhớ đệm, nên cần đo nhiều lượt và đối chiếu với cấu trúc vòng lặp.

