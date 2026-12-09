# Gợi ý chờ giá giảm
Hai hàm tính nhận list giá nguyên theo thứ tự ngày, trả list mới có cùng độ dài. Mỗi ô là số ngày tới mốc đầu tiên có giá thấp hơn hẳn. Giá bằng nhau không tính là giảm. Dãy tăng hoặc bằng nhau trả toàn 0, dãy giảm nghiêm ngặt trả 1 ở mỗi ô trừ ô cuối. Dãy rỗng trả [], một ngày trả [0]. `wait_message(prices, day)` nhận ngày nguyên đếm từ 1, trả thông báo có ngày và giá đích, hoặc thông báo chưa có giá thấp hơn. Ngày nằm ngoài lịch sử trả “Ngày không hợp lệ.”. Các hàm giữ nguyên đầu vào.

## Hai giải pháp

Cách 1 xét từng ngày i và đọc từ ngày ngay sau đó. Gặp giá thấp hơn thì ghi khoảng cách và dừng dò cho i.

    tạo kết quả toàn 0
    với mỗi i, duyệt j từ i + 1 tới cuối
        nếu giá[j] < giá[i], ghi j − i rồi dừng vòng trong

Cách 2 dùng stack lưu chỉ số ngày còn chờ. Khi giá hôm nay thấp hơn giá ở đỉnh, đây là ngày giảm đầu tiên cho mục ở đỉnh. Lấy mục đó ra và ghi khoảng cách, lặp cho tới khi đỉnh không còn thỏa, rồi đẩy ngày hôm nay vào.

    tạo kết quả toàn 0 và stack rỗng
    với mỗi ngày j
        khi stack còn phần tử và giá[j] < giá[đỉnh]
            lấy i khỏi stack, ghi j − i
        đẩy j lên stack

## Chạy tay

Giá theo ngày là 129, 125, 135, 140, 119, 119, 139 và 99 nghìn đồng. Cột stack ghi số ngày từ đáy tới đỉnh. Chỉ đếm phép so sánh giá.

| Ngày | Cách 1 xét ngày, số so sánh | Cách 2 giải quyết ngày, số so sánh | Stack sau ngày |
|---|---|---|---|
| 1 | 2, một | Không, 0 | 1 |
| 2 | 3,4,5, ba | 1, một | 2 |
| 3 | 4,5, hai | Không, một | 2,3 |
| 4 | 5, một | Không, một | 2,3,4 |
| 5 | 6,7,8, ba | 4,3,2, ba | 5 |
| 6 | 7,8, hai | Không, một | 5,6 |
| 7 | 8, một | Không, một | 5,6,7 |
| 8 | Không, 0 | 7,6,5, ba | Rỗng trước khi đẩy 8, sau đó là 8 |

Tổng 13 và 11 phép so sánh. Kết quả [1, 3, 2, 1, 3, 2, 1, 0].

## Đo và chọn

Python 3.14.5 trên Windows 11. timeit chạy một lần trên mỗi dãy giá tăng dần, tính bằng giây và tạo dữ liệu trước khi đo.

    n       Cách 1      Cách 2     So sánh giá C1 / C2
    5000    0.440321    0.000621     12497500 / 4999
    10000   1.775907    0.001357     49995000 / 9999
    20000   6.731424    0.002318    199990000 / 19999

Có thể thêm biến comparisons và tăng ngay trước mỗi phép so sánh giá, kể cả phép kiểm tra thất bại tại đỉnh. Trên dãy tăng, cách 1 có n(n−1)/2 phép so sánh và n lần tính điểm bắt đầu i+1. Cách 2 có n−1 phép so sánh và không tính khoảng cách vì không pop.

- Thời gian. Cách 1 O(n²) xấu nhất. Cách 2 O(n) vì mỗi chỉ số chỉ được push một lần, pop tối đa một lần.
- Bộ nhớ phụ ngoài kết quả. Cách 1 O(1), cách 2 O(n) khi stack giữ cả dãy.
- Số đo. Ở 20.000 mốc, cách 1 khoảng 6,73 giây còn cách 2 khoảng 0,00232 giây.
- Dễ đọc và bảo trì. Cách 1 gần với mô tả nghiệp vụ. Cách 2 cần giữ quy tắc chỉ pop khi giá giảm hẳn.
- Phù hợp bối cảnh. Chọn cách 2 cho wait_message vì lịch sử có thể dài 200.000 mốc. Test sẵn xác nhận ca dãy tăng ở kích thước đó chạy trong giới hạn một giây.
