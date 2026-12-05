# Sao kê MB Bank
## Đầu vào, đầu ra và cách xử lý

- Xem sao kê nhận số nguyên dương k và in tối đa k dòng mới nhất trước. Lịch sử rỗng trả danh sách rỗng. k vượt độ dài thì lấy hết. Ký tự hoặc số ngoài phạm vi bị báo lỗi và quay về menu.
- Ghi giao dịch nhận nội dung và số tiền dạng văn bản. Bỏ khoảng trắng quanh nội dung, kiểm tra nội dung khác rỗng và tiền là số nguyên khác 0. Chỉ sau khi hợp lệ mới sinh mã MB theo số thứ tự rồi thêm vào cuối lịch sử. Lỗi giữ nguyên lịch sử.
- Quan sát dung lượng nhận n từ 1 đến 100 ở menu. Thêm n phần tử bằng append và ghi lại số byte lúc list rỗng và mỗi lần kích thước đổi. n sai bị báo lỗi.
- Đo tốc độ dùng lịch sử giả lập, in thời gian trung bình mỗi lần chạy của hai hàm. Thoát kết thúc vòng lặp. Lựa chọn sai báo lỗi rồi in lại menu.

## So sánh hai cách sao kê

Khi chèn đầu ở lần thứ i (tính từ 0), i tham chiếu đang có phải dịch. Tổng là n(n−1)/2, nên bản cũ tốn O(n²). Bản mới bắt đầu ở chỉ số len(txs) − 1, lùi từng ô và append đến khi lấy đủ m = min(k, n) giao dịch. Thời gian O(m). Khi lấy toàn bộ lịch sử, cả hai dùng O(n) chỗ cho kết quả và O(1) bộ nhớ phụ ngoài list kết quả.

Đo bằng timeit trên Windows 11 AMD64, Python 3.14.5. Mỗi số là trung bình của 3 lần, dữ liệu được tạo trước khi đo.

    n       Chèn đầu (ms)   Đọc từ cuối (ms)
    20000       88,120           0,966
    40000      347,138           2,797
    80000     1237,557           5,625

Khi tăng gấp đôi n, bản cũ tăng khoảng 3,94 lần rồi 3,57 lần. Bản mới tăng khoảng 2,90 lần rồi 2,01 lần. Thời gian đo có thể dao động, còn số vòng đọc của bản mới tăng đúng gấp đôi khi lấy hết.

## Dung lượng khi thêm 40 phần tử

    Số phần tử   Kích thước (byte)   Tăng (byte)
     0                 56               —
     1                 88              32
     5                120              32
     9                184              64
    17                248              64
    25                312              64
    33                376              64

List dành chỗ dư mỗi lần tăng sức chứa. Phần lớn lần append chỉ ghi vào ô trống. Chi phí chuyển các tham chiếu khi vùng nhớ cần mở rộng được chia đều trên nhiều lần thêm, nên append có chi phí khấu hao O(1). Các kích thước trên đo phần list, không cộng kích thước các đối tượng mà list tham chiếu.

Bộ kiểm tra gốc đạt 6/6, gồm ca sao kê 300.000 giao dịch và ca nhập sai trên menu.
