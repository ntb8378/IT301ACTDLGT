# Sản phẩm đã xem gần đây
`RecentlyViewed(limit)` tạo lịch sử rỗng với giới hạn nguyên dương. Giới hạn sai gây ValueError với thông báo của đề. `view(product)` nhận mã dạng chuỗi, bỏ khoảng trắng hai đầu và đổi sang chữ hoa. Mã trống được bỏ qua. Nếu mã đã có, gỡ lần xuất hiện cũ trước khi thêm. Phương thức trả None. `items()` trả list mới, mã mới nhất đứng đầu. `clear()` làm rỗng lịch sử và giữ giới hạn. `set_limit(limit)` kiểm tra giới hạn trước khi sửa, giữ tối đa số mã mới nhất và trả None.

Đầu trái là phía mới nhất. Khi đầy, appendleft tự loại bên phải, tức mã cũ nhất. Ví dụ với giới hạn 3, xem SP01, SP02, SP03 rồi SP04 cho [SP04, SP03, SP02]. Xem lại SP02 thì gỡ SP02 ở phải, giữ [SP04, SP03], rồi thêm vào trái để được [SP02, SP04, SP03].

Maxlen chỉ đặt lúc tạo deque. Khi đổi giới hạn, đọc tối đa limit phần tử từ trái và tạo deque mới. Nếu chép cả deque cũ vào deque có maxlen nhỏ hơn, quá trình nạp từ trái sang phải có thể bỏ mất các mục mới.

| Đầu vào | Dự đoán | Chạy thật |
|---|---|---|
| Giới hạn 3, xem A B C D | D C B | D C B |
| Giới hạn 3, xem A B C A | A C B | A C B |
| Xem sp01, SP01 có khoảng trắng, rồi mã rỗng | SP01 | SP01 |
| Giới hạn 1, xem A rồi B | B | B |
| Giới hạn 4, xem A B C D, giảm còn 2 | D C | D C |
| Tăng từ 2 lên 3, xem E rồi F | F E D | F E D |
| Giới hạn 0, -1, 2.5 hoặc chuỗi 3 | ValueError | ValueError |
| 200.000 lượt, giới hạn 20 | SP49, SP48 đứng đầu, trong 2 giây | Đạt |

Với k mục đang giữ và giới hạn N, việc dò hoặc gỡ mã trong deque tốn O(k), tối đa k phép so sánh để tìm mã. appendleft tự nó O(1). Cách dùng list cũng phải dò mã và còn dịch phần tử khi chèn đầu. Vì vậy cả hai có trường hợp xấu nhất O(N) mỗi lượt, nhưng deque tránh được dịch cả hàng khi thêm mục mới. `items()` tốn O(k). `set_limit()` sao chép O(min(k, giới hạn mới)) mục và có thể cần O(k) thời gian để giải phóng deque cũ. Với N = 20, mỗi lượt chỉ dò tối đa 20 mã, nên tổng chi phí vẫn nhỏ dù số lượt xem lớn.
