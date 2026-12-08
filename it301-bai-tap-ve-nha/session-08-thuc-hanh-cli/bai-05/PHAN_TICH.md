# Bảng thông báo đơn hàng Tiki
## Luồng và dữ liệu

Khởi tạo bảng mẫu rồi đọc lựa chọn trong vòng lặp. Xem gần nhất nhận k nguyên dương và trả tối đa k nội dung, mới nhất trước. Nếu k lớn thì lấy hết, bảng rỗng trả list rỗng. Thêm nhận chuỗi đã bỏ khoảng trắng đầu cuối, chấp nhận từ 1 đến 60 ký tự và trả nội dung đã lưu. Xem thứ i nhận thứ tự từ 1 đến size, trả nội dung tương ứng. Khi lỗi, chương trình in lý do, trong đó giới hạn của i dùng size hiện tại, rồi quay về menu. Mục đo có hai lựa chọn và in thời gian theo ms. Mục thoát kết thúc vòng lặp.

## Chi phí

List chèn đầu phải dời các phần tử cũ nên mất O(n) cho một lần khi có n thông báo. Thêm liên tiếp n mục vào bảng rỗng mất O(n²). Danh sách liên kết tạo nút trỏ về head cũ rồi cập nhật head và size, nên một lần O(1), n lần O(n). List đọc theo chỉ số O(1); danh sách liên kết phải đi i−1 bước từ head để xem mục thứ i, tối đa O(n). Xem k mục mới nhất duyệt một lần với O(min(k,n)) thời gian và số ô trả về.

## Số đo thực tế

Python 3.14.5. Thời gian tính bằng ms, trung bình 3 lần. Khi đo đọc, dữ liệu và 200 chỉ số đã được chuẩn bị trước.

    Thêm đầu   list      liên kết
    10000      18.275     2.626
    20000      73.387     5.020
    40000     290.831     9.844

    Đọc vị trí  list      liên kết
    2000        0.00573    3.783
    4000        0.00570    7.847
    8000        0.00540   15.960

Khi n gấp đôi, phép thêm trên list tăng 4,02× rồi 3,96×. Trên danh sách liên kết tăng 1,91× rồi 1,96×. Với số lần đọc giữ nguyên, list gần như không đổi (0,99× rồi 0,95×), còn danh sách liên kết tăng 2,07× rồi 2,03×. Xu hướng khớp phân tích Big-O.

Bảng nhận nhiều thông báo mới và thường hiển thị vài mục đầu hưởng lợi từ danh sách liên kết. Màn hình thường xuyên nhảy tới mục thứ i hưởng lợi từ list vì đọc theo chỉ số nhanh. Bộ kiểm tra gốc đạt 6/6.
