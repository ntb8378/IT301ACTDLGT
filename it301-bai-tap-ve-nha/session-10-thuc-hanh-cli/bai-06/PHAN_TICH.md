# Màn hình bếp Jollibee
Menu khởi tạo năm đơn. Xem in mã, món và số chỗ đang dùng. Thêm nhận tên món từ 1 đến 40 ký tự sau khi bỏ khoảng trắng hai đầu, cấp mã tăng dần và trả cặp đơn mới, đơn bị đẩy ra hoặc None. Ghi lại đơn cũ trước khi append vì deque đầy sẽ tự bỏ nó. Tên sai báo lỗi trước khi cấp mã. Làm xong nhận mã đã chuẩn hóa, trả cặp mã và món, hoặc báo lỗi nếu mã đã rời màn hình. Đo in ba thời gian theo ms. Thoát kết thúc vòng lặp; lựa chọn sai báo lỗi rồi in lại menu.

Với N chỗ và m lượt thêm, cách del đầu dịch N−1 tham chiếu mỗi lượt đầy, tổng O(m + max(0,m−N) × N). Cắt lát sao chép tối đa N mục ở mỗi lượt, tổng O(m × min(m,N)), với m dương. Deque thêm cuối và tự loại đầu trong O(1), tổng O(m). Đơn bị loại khỏi màn hình chưa nhất thiết đã được phục vụ. finish phải tìm mã rồi gỡ mục, tốn O(N), phù hợp với sáu đơn. Nếu N lên 100.000 và thao tác xóa theo mã diễn ra thường xuyên, nên có chỉ mục mã đi kèm cấu trúc cho phép gỡ trực tiếp, chẳng hạn dict trỏ tới nút trong danh sách đôi.

Đo timeit với Python 3.14.5, mỗi phép đo một lượt gồm 20.000 lần thêm.

    N       del (ms)   cắt lát (ms)   deque (ms)
    1000    10.518       59.860         0.820
    2000    18.354       94.319         0.782
    4000    31.954      186.402         0.795

Khi N gấp đôi, ba cột lần lượt tăng khoảng 1,75× và 1,74×; 1,58× và 1,98×; 0,95× và 1,02×. Deque thích hợp vì thêm đơn không phải dịch hay sao chép các đơn khác. Bộ kiểm tra đạt 5/5.
