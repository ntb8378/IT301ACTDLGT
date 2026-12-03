# Phân tích hàng chờ đơn ở bếp trung tâm

Bản tham khảo có hỗ trợ AI.

## 1. Input / Output

| Thao tác | Đầu vào | Kết quả |
|---|---|---|
| `KitchenQueue(capacity)` | Số nguyên dương | Tạo hàng rỗng; sai kiểu hoặc không dương thì báo `ValueError` |
| `enqueue(code)` | Mã đơn, thường là chuỗi | `True` khi thêm được; `False` khi đầy và hàng giữ nguyên |
| `dequeue()` | Không có | Mã đơn đầu hàng; rỗng trả `None`. Ô vừa lấy được gán lại `None` |
| `peek()` | Không có | Mã đầu hàng, rỗng trả `None` |
| `size()` | Không có | Số đơn hiện có, bằng 0 nếu rỗng |
| `is_full()` | Không có | `True` khi đủ chỗ |
| `to_list()` | Không có | Danh sách mới theo thứ tự đến, hoặc `[]` nếu rỗng |

## 2. Trạng thái qua từng bước

Lưu `_head` làm chỉ số đầu hàng và `_count` làm số đơn. Sức chứa lấy từ độ dài `_data`.

| Bước | Ô 0, 1, 2 | Đầu hàng | Số đơn |
|---|---|---:|---:|
| Tạo hàng | —, —, — | 0 | 0 |
| Thêm A | A, —, — | 0 | 1 |
| Thêm B | A, B, — | 0 | 2 |
| Thêm C | A, B, C | 0 | 3 |
| Lấy A | —, B, C | 1 | 2 |
| Lấy B | —, —, C | 2 | 1 |
| Thêm D | D, —, C | 2 | 2 |
| Thêm E | D, E, C | 2 | 3 |

Hàng sau cùng theo thứ tự lấy là C, D, E.

## 3. Công thức

Khi còn chỗ, ô ghi là `(_head + _count) % capacity`. Sau khi lấy, xóa tham chiếu tại ô đầu rồi cập nhật đầu hàng thành `(_head + 1) % capacity`. Chỉ số 3 trong vùng 3 ô quay về 0 vì `3 % 3 == 0`.

Nếu sau này mở rộng, chép đơn thứ i từ ô `(_head + i) % capacity_cũ` sang ô i của vùng mới, với i từ 0 đến `_count - 1`. Đặt đầu hàng về 0 và giữ nguyên số đơn.

## 4. So với pop(0)

Khi hàng có đủ 50 đơn, mỗi lượt `pop(0)` dời 49 tham chiếu. Nếu hàng được bổ sung để đầy trước mỗi lượt lấy thì 200.000 lượt dời 9.800.000 tham chiếu. Số thực tế thấp hơn nếu hàng có lúc chưa đầy. Hàng vòng không dời các đơn còn lại.

## 5. Bộ dữ liệu thử

| Dữ liệu | Dự đoán | Kết quả kiểm tra |
|---|---|---|
| Hàng 2 chỗ, thêm A, B, C rồi lấy 3 lần | Từ chối C, lấy A, B, None | Đạt |
| Hàng 3 chỗ, thêm A, B, C, lấy 2 rồi thêm D, E | Lấy tiếp C, D, E | Đạt |
| Hàng 1 chỗ, thêm rồi lấy xen kẽ 5 lần | Mỗi lượt lấy đúng đơn vừa thêm | Đạt |
| Hàng 3 chỗ, thêm rồi lấy A | Cả 3 ô là None | Đạt |
| Kiểm tra mã của lớp | Không thêm bớt ô trong vùng cố định | Đạt |
| 200.000 đơn, lấy khi số đơn vượt 40 | 40 đơn cuối còn lại, dưới 1 giây | Đạt |
| Khởi tạo với 0, -3, 2.5 hoặc chuỗi | ValueError | Đạt |

## 6. Độ phức tạp

Khởi tạo vùng lưu trữ tốn O(capacity) thời gian và bộ nhớ. Mỗi thao tác thêm, lấy, xem đầu, đếm và kiểm tra đầy tốn O(1) thời gian và bộ nhớ phụ ngoài vùng đã cấp. Với m đơn đang chờ, `to_list()` tốn O(m) thời gian và O(m) chỗ cho danh sách trả về, tối đa O(capacity).
