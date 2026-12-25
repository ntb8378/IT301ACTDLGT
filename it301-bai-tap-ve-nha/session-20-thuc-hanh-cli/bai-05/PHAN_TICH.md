# Phân tích và thiết kế: sao kê BIDV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê | Không nhập thêm | Mỗi giao dịch một dòng `<ngày> \| <mã> \| <tiền>đ \| <nội dung>` theo thứ tự ngày | Sổ rỗng: không in dòng giao dịch nào |
| 2. Thêm giao dịch | `Ngày` (`YYYY-MM-DD`), `Số tiền` (`int` khác 0, `-500000000..500000000`), `Nội dung` (`1..30` ký tự sau `.strip()`) | `Đã thêm <mã> ở vị trí <i>` (chỉ số từ 0), chèn sau các giao dịch cùng ngày | Bẫy 4 (ngày cũ, lỗi): chèn đúng chỗ, `dates` khớp `rows`; sai ngày → `Lỗi: Ngày phải có dạng YYYY-MM-DD`; sai tiền (`0`, `1.5`, ngoài khoảng) → `Lỗi: Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000`; nội dung rỗng/`>30` → `Lỗi: Nội dung phải có từ 1 đến 30 ký tự` (không tăng `next_no`) |
| 3. Tra giao dịch theo khoảng ngày | `Từ ngày`, `Đến ngày` (`YYYY-MM-DD`) | Các giao dịch trong `[từ, đến]` và dòng `Có <k> giao dịch \| tiền vào <…> \| tiền ra <…>` | Bẫy 1: gồm đủ các giao dịch cùng ngày ở cả hai đầu; Bẫy 2 (không có / sổ rỗng): `Có 0 giao dịch \| tiền vào 0đ \| tiền ra 0đ`; Bẫy 3: khoảng ngược → `Lỗi: Khoảng ngày không hợp lệ: <từ> - <đến>`; sai ngày → `Lỗi: Ngày phải có dạng YYYY-MM-DD` |
| 4. Đo so sánh hai cách tra | Không nhập thêm (`sizes = (20000, 40000, 80000)`, `queries = 200`) | Bảng `n \| duyệt cả sổ (ms) \| bisect (ms)` | Bẫy 5: 20.000 lần tra trên 200.000 giao dịch xong trong ≤ 2 giây; `bounds` không dùng vòng lặp |
| 5. Thoát | Không nhập thêm | `Sổ có <số_giao_dịch> giao dịch. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo statement = Statement(make_rows()) gồm 8 giao dịch mẫu (next_no = 9).
2. Lặp vô hạn:
   a. Gọi show_menu() in 5 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip().
   c. choice == "1": gọi show_rows(statement.rows).
   d. choice == "2": đọc ngày, số tiền, nội dung; gọi statement.add(...) -> in "Đã thêm <mã> ở vị trí <pos>" hoặc "Lỗi: <msg>".
   e. choice == "3": đọc Từ ngày, Đến ngày; gọi statement.period(...) và statement.summary(...) -> show_rows + dòng tổng hợp, hoặc "Lỗi: <msg>".
   f. choice == "4": gọi benchmark() và in bảng ms.
   g. choice == "5": in "Sổ có <len(statement.rows)> giao dịch. Tạm biệt!" và thoát.
   h. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. Chọn bisect_left / bisect_right; bảng hai mốc

- **Ngày đầu `start` của khoảng `[start, end]`**: chọn **`bisect_left(dates, start)`** vì khoảng tính gồm cả `start`; `bisect_left` trả về chỉ số của giao dịch **đầu tiên** có ngày `>= start` (nếu có nhiều giao dịch cùng ngày `start`, lấy từ giao dịch đầu tiên).
- **Ngày cuối `end` của khoảng `[start, end]`**: chọn **`bisect_right(dates, end)`** vì khoảng tính gồm cả `end`; `bisect_right` trả về chỉ số **ngay sau** giao dịch cuối cùng có ngày `<= end`, nên lát cắt `rows[left:right]` chứa trọn mọi giao dịch ngày `end`.
- **Vị trí thêm giao dịch mới ở ngày `date`**: chọn **`bisect_right(dates, date)`** vì giao dịch mới phát sinh sau phải đứng **sau** mọi giao dịch đã có của cùng ngày đó.

Bảng hai mốc `(left, right)` trên `dates` mẫu (`["2026-12-01", "2026-12-01", "2026-12-03", "2026-12-05", "2026-12-05", "2026-12-05", "2026-12-08", "2026-12-10"]`):

| Khoảng ngày | `left = bisect_left` | `right = bisect_right` | Số giao dịch (`right - left`) |
|---|---|---|---|
| `2026-12-01` → `2026-12-05` (Bẫy 1) | `0` | `6` | `6` (`GD0001`..`GD0006`) |
| `2026-12-05` → `2026-12-05` (Bẫy 1) | `3` | `6` | `3` (`GD0004`..`GD0006`) |
| `2026-12-06` → `2026-12-07` (Bẫy 2) | `6` | `6` | `0` (`[]`) |
| `2026-11-01` → `2026-11-30` (Bẫy 2) | `0` | `0` | `0` (`[]`) |

## 4. List dates song song

- **Vì sao cần list `dates` riêng thay vì tìm thẳng trên `rows`?**
  - Mỗi phần tử trong `rows` là tuple 4 trường `(ngày, mã, số_tiền, nội_dung)`. Không thể truyền thẳng chuỗi `start`/`end` vào `bisect_left(rows, start)` vì Python không so sánh được `tuple` với `str` (`TypeError`), cũng không truyền `(start,)` một cách an toàn cho `bisect_right` vì `(end,)` luôn nhỏ hơn `(end, "GD0001", ...)` nên `bisect_right(rows, (end,))` sẽ bỏ sót toàn bộ giao dịch ngày `end`!
  - Giữ `dates = [r[0] for r in rows]` chứa thuần chuỗi ngày giúp gọi thẳng `bisect_left(self.dates, start)` và `bisect_right(self.dates, end)` ở tốc độ C của `bisect` mà không cần `key=` (vốn phải gọi hàm Python mỗi bước so sánh).
- **Cái giá phải trả khi thêm giao dịch**:
  1. Tốn thêm bộ nhớ $O(n)$ để lưu `self.dates`.
  2. Khi `add` chèn vào giữa (giao dịch ngày cũ), phải gọi `insert(pos, ...)` trên **cả hai list** `self.dates` và `self.rows` (mất $O(n)$ dịch chuyển phần tử) và luôn đảm bảo đồng bộ `dates[i] == rows[i][0]`.

## 5. Số đo và Big-O

| n | duyệt cả sổ (ms) | bisect (ms) |
|---|---|---|
| 20000 | 566.9 | 0.74 |
| 40000 | 1521.2 | 0.80 |
| 80000 | 4223.7 | 1.96 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`), `queries = 200`, hạt giống `20`.

- **Độ phức tạp cho $q$ lần tra trên sổ có $n$ giao dịch**:
  - `period_scan`: Thời gian $O(q \cdot n)$ (mỗi lần tra duyệt toàn bộ $n$ dòng); bộ nhớ phụ $O(k)$ với $k$ là số giao dịch khớp.
  - `bounds`: Thời gian $O(q \log n)$ (hai lần gọi `bisect`, mỗi lần $O(\log n)$); bộ nhớ phụ $O(1)$ (`period` thêm $O(k)$ cho lát cắt trả về).
- **Nhận xét khi $n$ gấp đôi**:
  - `period_scan` tăng mạnh theo tỉ lệ tuyến tính (thực tế ~2,7x mỗi lần gấp đôi trên 200 truy vấn: `566.9 → 1521.2 → 4223.7 ms`).
  - `bounds` tăng rất chậm theo $\log n$ (chỉ dao động quanh `0.74 → 0.80 → 1.96 ms`, nhanh hơn `period_scan` hơn **2.000 lần** ở $n = 80.000$).
