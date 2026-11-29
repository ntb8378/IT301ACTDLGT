# Phân tích chuỗi ngày doanh thu tăng liên tiếp

## 1. Đầu vào và kết quả

Cả hai hàm nhận một danh sách số, mỗi số là doanh thu của một ngày. Các số được xếp theo thứ tự thời gian và ngày đầu tiên được đánh số 1. Hàm `longest_growth_streak` trả về một bộ ba gồm độ dài chuỗi tăng dài nhất, ngày bắt đầu và số lần so sánh doanh thu. Hàm `streak_message` dùng kết quả đó để tạo thông báo cho người bán. Nếu tìm được chuỗi tăng từ hai ngày trở lên, ngày kết thúc được tính bằng ngày bắt đầu cộng độ dài rồi trừ 1.

Với dữ liệu tháng 11 trong bảng chạy tay, hàm trả về `(4, 3, 8)` và thông báo chuỗi dài nhất kéo dài 4 ngày, từ ngày 3 đến ngày 6. Với `[9, 8, 6, 6, 2]`, hai ngày có cùng doanh thu không tạo thành cặp tăng. Kết quả là `(1, 1, 4)` và thông báo chưa có hai ngày liên tiếp nào doanh thu tăng.

Danh sách `[5, 7, 9, 3, 4, 6]` có hai chuỗi cùng dài 3 ngày, nên hàm chọn chuỗi xuất hiện trước, trả về `(3, 1, 5)` và báo từ ngày 1 đến ngày 3. Với `[4, 6, 2, 3, 5, 8]`, chuỗi dài nhất kéo đến ngày cuối. Hàm trả về `(4, 3, 5)` và báo từ ngày 3 đến ngày 6.

Nếu chỉ có một ngày, chẳng hạn `[10]`, kết quả là `(1, 1, 0)` và thông báo chưa có hai ngày liên tiếp nào doanh thu tăng. Nếu danh sách rỗng, kết quả là `(0, None, 0)` và thông báo chưa có dữ liệu doanh thu.

## 2. Cách theo dõi chuỗi

Khi xét từng ngày, mình dùng `current_length` và `current_start` để ghi độ dài và ngày bắt đầu của chuỗi đang xét. Hai biến `best_length` và `best_start` giữ thông tin của chuỗi dài nhất đã gặp. Biến `comparisons` tăng một lần mỗi khi so doanh thu của ngày hiện tại với ngày ngay trước đó.

Nếu hôm nay có doanh thu cao hơn hôm qua, chuỗi hiện tại dài thêm một ngày. Nếu doanh thu bằng hoặc thấp hơn hôm qua, chuỗi mới bắt đầu từ hôm nay và có độ dài 1. Ngay sau đó, mình kiểm tra xem chuỗi hiện tại đã dài hơn chuỗi tốt nhất chưa. Chỉ cập nhật khi nó dài hơn để khi hai chuỗi bằng nhau vẫn giữ được chuỗi xuất hiện trước. Kiểm tra sau mỗi ngày cũng giúp ghi nhận chuỗi tăng kéo dài tới cuối danh sách.

## 3. Bảng chạy tay trên ví dụ ở mục 1

| Ngày | Doanh thu | Tăng so với hôm trước? | current_length | current_start | best_length | best_start | comparisons |
|---|---|---|---|---|---|---|---|
| 1 | 12 | — | 1 | 1 | 1 | 1 | 0 |
| 2 | 15 | Có | 2 | 1 | 2 | 1 | 1 |
| 3 | 15 | Không | 1 | 3 | 2 | 1 | 2 |
| 4 | 18 | Có | 2 | 3 | 2 | 1 | 3 |
| 5 | 21 | Có | 3 | 3 | 3 | 3 | 4 |
| 6 | 25 | Có | 4 | 3 | 4 | 3 | 5 |
| 7 | 20 | Không | 1 | 7 | 4 | 3 | 6 |
| 8 | 22 | Có | 2 | 7 | 4 | 3 | 7 |
| 9 | 30 | Có | 3 | 7 | 4 | 3 | 8 |

## 4. Mã giả

    Nếu danh sách rỗng, trả về (0, None, 0)
    Đặt hai độ dài và hai ngày bắt đầu bằng 1
    Đặt số lần so sánh bằng 0
    Với mỗi ngày từ ngày 2 đến ngày cuối:
        Tăng số lần so sánh lên 1
        Nếu doanh thu hôm nay lớn hơn hôm qua:
            Tăng độ dài hiện tại lên 1
        Ngược lại:
            Đặt độ dài hiện tại bằng 1
            Đặt ngày bắt đầu hiện tại bằng ngày hôm nay
        Nếu độ dài hiện tại lớn hơn độ dài tốt nhất:
            Lưu độ dài và ngày bắt đầu hiện tại vào kỷ lục
    Trả về (độ dài tốt nhất, ngày bắt đầu tốt nhất, số lần so sánh)

## 5. Độ phức tạp

Gọi `n` là số ngày. Nếu thử bắt đầu từ từng ngày rồi tiếp tục so sánh đến khi chuỗi tăng kết thúc, trường hợp xấu nhất là doanh thu tăng đều. Với 1.000 ngày, bắt đầu từ ngày 1 cần 999 lần so sánh, bắt đầu từ ngày 2 cần 998 lần, và cứ thế đến ngày 999 cần 1 lần. Tổng là 499.500 lần so sánh. Cách này có thời gian `O(n²)` và bộ nhớ phụ `O(1)` nếu chỉ dùng biến đếm.

Cách duyệt một lượt so sánh mỗi cặp ngày liền nhau đúng một lần. Với 1.000 ngày, số lần so sánh là 999. Khi có `n` ngày, thời gian là `O(n)`. Số biến dùng thêm giữ cố định nên bộ nhớ phụ là `O(1)`. Hàm tạo thông báo gọi hàm tìm chuỗi một lần nên có cùng độ phức tạp theo cách đếm của bài.

## 6. Nếu cần tìm cả chuỗi giảm

Để tìm chuỗi giảm, mình kéo dài chuỗi khi doanh thu hôm nay thấp hơn hôm qua. Nếu muốn biết cả hai kết quả, có thể theo dõi chuỗi tăng và chuỗi giảm ngay trong cùng một lượt. Khi doanh thu tăng, kéo dài chuỗi tăng và bắt đầu lại chuỗi giảm từ hôm nay. Khi doanh thu giảm, làm ngược lại. Nếu hai ngày bằng nhau thì cả hai chuỗi đều bắt đầu lại từ hôm nay. Cách này dùng thêm một số biến cố định, nên thời gian vẫn là `O(n)` và bộ nhớ phụ vẫn là `O(1)`.
