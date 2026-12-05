# Lọc người chơi minigame Shopee
## Đầu vào, đầu ra và luồng menu

- Ghi lượt nhận mã dạng văn bản sau khi bỏ khoảng trắng. Mã hợp lệ có tối đa 6 chữ số, từ 0 đến 999999. Ví dụ 000003 lưu thành số 3. Mã sai báo lỗi và giữ nguyên danh sách.
- Danh sách người chơi nhận lựa chọn 1 hoặc 2. Hai cách đều trả list mới, mỗi mã một lần theo lượt xuất hiện đầu tiên. Menu in tổng số và tối đa 10 mã, đủ 6 chữ số. Hàng rỗng trả list rỗng. Sai lựa chọn báo lỗi rồi quay về menu.
- Đếm lượt nhận mã hợp lệ, duyệt danh sách và trả số lần xuất hiện. Mã chưa từng lắc có 0 lượt.
- Đo hai giải pháp dùng dữ liệu giả lập và in thời gian mỗi cách theo ms. Thoát kết thúc vòng lặp. Lỗi dữ liệu được bắt ở menu để chương trình tiếp tục.

## Hai giải pháp

    GP1: duyệt từng mã, dò mã trong list kết quả; chưa có thì thêm.
    GP2: tạo list đánh dấu gồm 1.000.000 ô False.
         Duyệt từng mã, đọc ô có chỉ số chính là mã đó.
         Nếu ô còn False thì đổi thành True và thêm mã vào kết quả.

Cả hai đi qua tám lượt mẫu theo đúng thứ tự.

    Lượt   Mã       Cả hai cách
    1      100245   Thêm
    2      532001   Thêm
    3      100245   Bỏ qua
    4      777777   Thêm
    5      532001   Bỏ qua
    6      100245   Bỏ qua
    7      000003   Thêm
    8      888120   Thêm

GP1 phải dò hết các mã đã gặp khi mã mới chưa có. Với n mã khác nhau, số lần so sánh là n(n−1)/2. Với miền thực tế có M = 1.000.000 mã, độ dài phần dò luôn bị chặn bởi M. GP2 tận dụng miền mã nguyên liên tiếp, nên tra dấu trực tiếp dù mã là 0 hay 999999.

## Đo và chọn giải pháp

Đo bằng timeit, một lần mỗi mức, Python 3.14.5 trên Windows 11 AMD64.

    n      GP1 (ms)   GP2 (ms)
    2000      8,539      3,301
    4000     34,098      3,345
    8000    143,698      4,047

- Tốc độ. GP1 có cận O(n × min(n, M)), cho tăng bậc hai khi mọi mã khác nhau và n chưa vượt M. GP2 tốn O(M + n), gồm khởi tạo bảng và duyệt lượt. Với miền mã cố định, phần duyệt tăng tuyến tính theo n.
- Bộ nhớ phụ. Ngoài list kết quả, GP1 dùng O(1), GP2 dùng O(M). List đánh dấu đo bằng sys.getsizeof là 8.000.056 byte, khoảng 7,63 MiB. Hai cách cần thêm O(u) chỗ cho u người chơi trả về.
- Dễ đọc. GP1 dùng trực tiếp phép kiểm tra có mã trong kết quả. GP2 cần hiểu mã được dùng làm chỉ số.
- Dễ bảo trì. GP1 không phụ thuộc miền chỉ số. GP2 dùng MAX_ID và cần dữ liệu đã được kiểm tra khi ghi lượt.
- Phù hợp bối cảnh. Chọn GP2 cho đợt nhiều lượt vì số đo ở 8.000 lượt nhanh hơn khoảng 35 lần và ca 300.000 lượt đạt giới hạn một giây.

Bộ kiểm tra gốc đạt 7/7, gồm 200 bộ ngẫu nhiên đối chiếu hai giải pháp và ca nhập sai trên menu.
