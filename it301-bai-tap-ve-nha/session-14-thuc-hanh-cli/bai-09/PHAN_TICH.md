
# Phân tích và thiết kế: báo cáo giao dịch VPBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số giao dịch | Không nhập thêm | `Đang có <số> giao dịch.` | Hoạt động bình thường ngay cả khi danh sách rỗng (`0` giao dịch) |
| 2. Thêm giao dịch | `Mã khách` (`str`, `KH` + 2..6 chữ số, không phân biệt hoa thường), `Số tiền` (`str` số nguyên dương) | `Đã thêm giao dịch của <MÃ>.` | Bẫy nhập sai mã: `Lỗi: Mã khách phải là KH và 2 đến 6 chữ số`; sai số tiền (`0`, `-5`, `1.5`, rỗng): `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Báo cáo khách giao dịch nhiều lần | `Ngưỡng số giao dịch` (`str`, chuyển qua `parse_k` thành `int >= 1`) | Mỗi khách đạt ngưỡng một dòng: `<MÃ>: <số> giao dịch, <tiền>đ` (phân tách hàng nghìn bằng `.`), giữ thứ tự xuất hiện đầu | Bẫy 1 & 2 (khách có giao dịch đầu `0` hoặc âm như `KH03`): vẫn giữ vị trí xuất hiện đầu khi đạt ngưỡng; không có ai đạt ngưỡng / rỗng: `Không có khách nào đạt ngưỡng.`; Bẫy 3 (ngưỡng `0`, âm, thực, chữ): `Lỗi: Ngưỡng phải là số nguyên từ 1 trở lên` |
| 4. Đo bản cũ và bản mới | Không nhập thêm (`SIZES = (2000, 4000, 8000)`) | Bảng `n \| bản cũ (ms) \| bản mới (ms)` với `k = 3` | Bẫy 4 & 5: `report_fast` không gọi `report_slow`, xử lý 400.000 giao dịch của 100.000 khách trong ≤ 2 giây |
| 5. Thoát | Không nhập thêm | `Đã xuất báo cáo. Tạm biệt!` rồi thoát | Menu chính chọn ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo transactions = make_transactions() (10 giao dịch mẫu).
2. Lặp vô hạn:
   a. Gọi show_menu() in 5 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip().
   c. choice == "1": in "Đang có <len(transactions)> giao dịch.".
   d. choice == "2": đọc Mã khách và Số tiền, gọi add_transaction(...); nếu ValueError in "Lỗi: <msg>".
   e. choice == "3": đọc Ngưỡng, gọi parse_k(k_text) rồi report_fast(transactions, k); nếu rỗng in "Không có khách nào đạt ngưỡng.", ngược lại in từng dòng; nếu ValueError in "Lỗi: <msg>".
   f. choice == "4": gọi benchmark((2000, 4000, 8000)) và in bảng ms.
   g. choice == "5": in "Đã xuất báo cáo. Tạm biệt!" và thoát vòng lặp.
   h. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. Số đo trên máy của bạn

Đo trên Python 3.14.5, Windows 11 (`AMD64`), `k = 3`, `workload(n)` có `n` giao dịch của `n // 4` khách:

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 2000 | 218.29 | 1.45 |
| 4000 | 871.77 | 2.49 |
| 8000 | 3416.80 | 5.00 |

## 4. Phân tích report_slow

Gọi $n$ là số giao dịch trong `transactions` và $m \le n$ là số mã khách khác nhau.

`report_slow` gồm hai giai đoạn duyệt lồng nhau:
1. **Chỗ duyệt thứ nhất (tạo danh sách `customers`)**: với mỗi trong $n$ giao dịch, kiểm tra `if code not in customers:`. Vì `customers` là `list`, phép `not in` phải so sánh tuần tự với tối đa $m$ phần tử đã có (trung bình $\approx m/2$ phép so sánh nếu phân bố đều, và đúng $\frac{m(m-1)}{2}$ phép so sánh riêng cho $m$ khách đầu tiên; khi các giao dịch rải đều trên $m$ khách, tổng số phép so sánh khoảng $\Theta(n \cdot m)$).
   - **Vì sao `code not in customers` cũng tốn kém?** Vì `not in` trên `list` không dùng hàm băm mà duyệt tuyến tính từ đầu danh sách; khi $m = 100.000$ và $n = 400.000$, chỉ riêng bước gom mã khách đã tốn hàng chục tỷ phép so sánh chuỗi.
2. **Chỗ duyệt thứ hai (cộng dồn cho từng khách)**: vòng ngoài lặp qua $m$ mã khách, mỗi lần lại quét toàn bộ $n$ giao dịch bên trong (`customer.strip().upper() == code`), thực hiện đúng $m \cdot n$ phép so sánh mã khách (và chuẩn hóa chuỗi lại $m \cdot n$ lần).

Tổng số phép so sánh của `report_slow`: $\Theta(n \cdot m)$. Trong `workload(n)` với $m = n/4$, độ phức tạp là $\Theta(n^2)$ (đúng như kết quả đo tăng ~4 lần mỗi khi $n$ gấp đôi: 218 ms → 872 ms → 3417 ms).

## 5. Thiết kế report_fast

Dùng một `dict` duy nhất `stats_by_customer` ánh xạ `mã_khách -> [số_giao_dịch_hợp_lệ, tổng_tiền]` trong **một lượt** duyệt `transactions`:
- Ngay khi gặp `code = customer.strip().upper()`, nếu chưa có trong `stats_by_customer` thì tạo `[0, 0]` (giữ đúng vị trí xuất hiện đầu tiên kể cả khi giao dịch đầu có `amount <= 0` — xử lý triệt để Bẫy 2).
- Chỉ khi `amount > 0` mới tăng `entry[0] += 1` và `entry[1] += amount`.
- Cuối hàm duyệt `stats_by_customer.items()` một lần ($m$ phần tử) để lọc `entry[0] >= k`.

Trạng thái `stats_by_customer` sau từng giao dịch của `make_transactions()`:

| Lượt | Giao dịch | `stats_by_customer` sau lượt |
|---|---|---|
| 1 | `("KH01", 500000)` | `{"KH01": [1, 500000]}` |
| 2 | `("KH02", 120000)` | `{"KH01": [1, 500000], "KH02": [1, 120000]}` |
| 3 | `("kh01 ", 300000)` | `{"KH01": [2, 800000], "KH02": [1, 120000]}` |
| 4 | `("KH03", 0)` | `{"KH01": [2, 800000], "KH02": [1, 120000], "KH03": [0, 0]}` |
| 5 | `("KH02", 80000)` | `{"KH01": [2, 800000], "KH02": [2, 200000], "KH03": [0, 0]}` |
| 6 | `("KH01", 200000)` | `{"KH01": [3, 1000000], "KH02": [2, 200000], "KH03": [0, 0]}` |
| 7 | `("KH04", 1000000)` | `{"KH01": [3, 1000000], "KH02": [2, 200000], "KH03": [0, 0], "KH04": [1, 1000000]}` |
| 8 | `("KH03", 50000)` | `{"KH01": [3, 1000000], "KH02": [2, 200000], "KH03": [1, 50000], "KH04": [1, 1000000]}` |
| 9 | `("KH02", -5000)` | `{"KH01": [3, 1000000], "KH02": [2, 200000], "KH03": [1, 50000], "KH04": [1, 1000000]}` |
| 10 | `("KH02", 70000)` | `{"KH01": [3, 1000000], "KH02": [3, 270000], "KH03": [1, 50000], "KH04": [1, 1000000]}` |

- **Độ phức tạp `report_fast`**: Thời gian trung bình $O(n)$ (mỗi giao dịch tra/ghi `dict` trong $O(1)$ trung bình, cộng vòng lọc cuối $O(m) \le O(n)$); Bộ nhớ phụ $O(m)$ để lưu thống kê cho $m$ khách hàng khác nhau.

## 6. Nghiên cứu mở rộng

- **`collections.defaultdict`**: Là lớp con của `dict` nhận một hàm tạo giá trị mặc định (`default_factory`, ví dụ `lambda: [0, 0]`). Khi truy cập khóa chưa tồn tại qua `stats[code]`, `defaultdict` tự gọi hàm tạo và chèn vào bảng, giúp bỏ đoạn `if entry is None: ...`.
- **`collections.Counter`**: Là lớp con của `dict` chuyên đếm tần suất đối tượng hashable. Khóa chưa có trả về `0` khi đọc, và có sẵn phương thức `most_common(k)` trả về `k` phần tử có tần suất lớn nhất theo thứ tự giảm dần (dùng heap kích thước `k` hoặc sắp xếp tùy `k`). Lưu ý: nếu muốn giữ vị trí khách xuất hiện đầu tiên kể cả khi giao dịch đầu có `amount <= 0`, vẫn cần ghi nhận `counts[code] = 0` khi gặp lần đầu.

Kết quả chạy `nghien_cuu.py` trên `workload(400000)` (400.000 giao dịch, 100.000 khách, `k = 4`, Python 3.14.5):
- Kiểm tra bằng nhau (`report_fast == report_defaultdict == report_counter`): `True`
- `dict` thường (`report_fast`): `336.14 ms`
- `collections.defaultdict`: `346.02 ms`
- `collections.Counter`: `631.98 ms` (chậm hơn vì vừa quản lý `Counter` vừa quản lý thêm `dict` tổng tiền và logic khởi tạo khóa)
- Top 3 khách nhiều giao dịch nhất (`most_common(3)`): `[('KH00000', 4), ('KH00001', 4), ('KH00002', 4)]`

