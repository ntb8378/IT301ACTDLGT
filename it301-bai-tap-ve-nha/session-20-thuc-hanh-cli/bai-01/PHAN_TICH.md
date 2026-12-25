# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | Không nhập thêm | Mỗi sản phẩm một dòng `<vị trí>. <mã> \| <tên>` (vị trí từ `0`, xếp tăng dần theo mã) | Bẫy 3 (kho rỗng): không in dòng sản phẩm nào |
| 2. Tra mã sản phẩm | `Mã sản phẩm` (`str`, dạng `PNJ` + 4 chữ số, không phân biệt hoa thường) | `Tìm thấy <mã> \| <tên> ở vị trí <i> (<k> lần xét)` hoặc `Không có <mã> (<k> lần xét)` | Bẫy 1 (`PNJ1003`, `PNJ1030`): tìm thấy ở vị trí `0`, `6` với `3` lần xét; Bẫy 2 (`PNJ1020`, `PNJ1000`, `PNJ1099`): `Không có <mã> (3 lần xét)`; Bẫy 3 (kho rỗng): `Không có <mã> (0 lần xét)`; Bẫy 5: 20.000 lần tra trên 9.000 mã xong trong ≤ 2 giây, tối đa 14 lần xét; sai định dạng → `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` |
| 3. Thêm sản phẩm | `Mã sản phẩm` (`PNJ` + 4 chữ số), `Tên sản phẩm` (`1..30` ký tự sau `.strip()`) | `Đã thêm <mã> ở vị trí <i>` (chèn đúng chỗ giữ danh sách xếp tăng dần) | Bẫy 3 (kho rỗng): chèn vào vị trí `0`; Bẫy 4 (đầu/cuối/trùng/sai tên): chèn giữ thứ tự; trùng mã → `Lỗi: Mã sản phẩm đã có: <mã>`; sai tên → `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự`; sai mã → `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` (không thêm khi lỗi) |
| 4. Thoát | Không nhập thêm | `Kho có <n> sản phẩm. Tạm biệt!` và thoát | Menu chính chọn ngoài `1–4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```text
1. Khởi tạo items = make_stock() gồm 7 sản phẩm mẫu đã xếp theo mã.
2. Lặp vô hạn:
   a. Gọi show_menu() in 4 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-4): ").strip().
   c. choice == "1": duyệt items in "<idx>. <code> | <name>".
   d. choice == "2": đọc Mã sản phẩm -> gọi check_code(raw) rồi find_item(items, code):
      - pos is not None -> in "Tìm thấy <code> | <name> ở vị trí <pos> (<steps> lần xét)".
      - ngược lại -> in "Không có <code> (<steps> lần xét)".
      - nếu ValueError -> in "Lỗi: <msg>".
   e. choice == "3": đọc Mã sản phẩm và Tên sản phẩm -> gọi add_item(items, raw, name):
      - thành công -> in "Đã thêm <code> ở vị trí <pos>".
      - nếu ValueError -> in "Lỗi: <msg>".
   f. choice == "4": in "Kho có <len(items)> sản phẩm. Tạm biệt!" và thoát vòng lặp.
   g. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.".
```

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

**Giải thuật `find_item(items, code)` trên đoạn đóng `[lo, hi]`**:
- **B1**: Khởi tạo `lo = 0`, `hi = len(items) - 1`, `steps = 0`.
- **B2**: Trong khi `lo <= hi`:
  - Tính `mid = (lo + hi) // 2` và tăng `steps += 1`.
  - Lấy `mid_code = items[mid][0]`.
  - Nếu `mid_code == code`: trả ngay `(mid, steps)`.
  - Nếu `mid_code < code`: bỏ nửa trái bằng `lo = mid + 1`.
  - Ngược lại (`mid_code > code`): bỏ nửa phải bằng `hi = mid - 1`.
- **B3**: Khi thoát vòng lặp (`lo > hi`), trả `(None, steps)`.

**Lưu đồ**:
```mermaid
flowchart TD
    S([Bắt đầu find_item]) --> I[lo=0, hi=n-1, steps=0]
    I --> W{lo <= hi?}
    W -- Không --> NF([Trả None, steps])
    W -- Có --> M[mid = lo+hi // 2; steps += 1]
    M --> C1{items mid == code?}
    C1 -- Có --> F([Trả mid, steps])
    C1 -- Không --> C2{items mid < code?}
    C2 -- Có --> L[lo = mid + 1] --> W
    C2 -- Không --> H[hi = mid - 1] --> W
```

**Chạy tay trên 7 mã mẫu** (`0: PNJ1003, 1: PNJ1008, 2: PNJ1012, 3: PNJ1017, 4: PNJ1021, 5: PNJ1026, 6: PNJ1030`):

1. **Tra `PNJ1003` (mã đầu)**:
   - Lần 1: `lo=0, hi=6, mid=3` (`PNJ1017 > PNJ1003`) → `hi = 2`.
   - Lần 2: `lo=0, hi=2, mid=1` (`PNJ1008 > PNJ1003`) → `hi = 0`.
   - Lần 3: `lo=0, hi=0, mid=0` (`PNJ1003 == PNJ1003`) → trả `(0, 3)`.
2. **Tra `PNJ1030` (mã cuối)**:
   - Lần 1: `lo=0, hi=6, mid=3` (`PNJ1017 < PNJ1030`) → `lo = 4`.
   - Lần 2: `lo=4, hi=6, mid=5` (`PNJ1026 < PNJ1030`) → `lo = 6`.
   - Lần 3: `lo=6, hi=6, mid=6` (`PNJ1030 == PNJ1030`) → trả `(6, 3)`.
3. **Tra `PNJ1020` (không có, nằm giữa)**:
   - Lần 1: `lo=0, hi=6, mid=3` (`PNJ1017 < PNJ1020`) → `lo = 4`.
   - Lần 2: `lo=4, hi=6, mid=5` (`PNJ1026 > PNJ1020`) → `hi = 4`.
   - Lần 3: `lo=4, hi=4, mid=4` (`PNJ1021 > PNJ1020`) → `hi = 3`.
   - Kiểm tra `4 <= 3` (Sai) → thoát vòng lặp, trả `(None, 3)`.

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

- **Vì sao điều kiện phải là `lo <= hi`?**
  - Vì ta cập nhật loại bỏ hẳn `mid` ở cả hai nhánh (`lo = mid + 1` hoặc `hi = mid - 1`) nên đoạn tìm kiếm `[lo, hi]` là **đoạn đóng** chứa các ứng viên còn lại.
  - Khi đoạn thu hẹp còn đúng **1 phần tử** (`lo == hi`), phần tử tại `lo` chính là phần tử chưa hề được kiểm tra!
  - Nếu viết `while lo < hi:` khi tra mã đầu `PNJ1003` (hoặc mã cuối `PNJ1030`): sau 2 lần xét ta còn `lo = 0, hi = 0` (`lo == hi`), điều kiện `0 < 0` sai ngay nên vòng lặp dừng sớm mà chưa xét `items[0]`, dẫn tới báo nhầm "không có" cho cả mã đầu và mã cuối.
- **Vì sao vòng lặp luôn dừng?**
  - Độ dài đoạn đóng là $L = hi - lo + 1 \ge 0$ (số nguyên).
  - Trong mỗi vòng lặp mà chưa tìm thấy `code`:
    - Nếu `lo = mid + 1`: `hi - lo_mới <= hi - ((lo + hi)//2 + 1) < hi - lo`, độ dài $L$ giảm ít nhất một nửa (và ít nhất 1 đơn vị).
    - Nếu `hi = mid - 1`: `hi_mới - lo <= ((lo + hi)//2 - 1) - lo < hi - lo`, độ dài $L$ cũng giảm nghiêm ngặt (ít nhất một nửa và ít nhất 1 đơn vị).
  - Vì $L$ là số nguyên dương giảm ngặt sau mỗi lần lặp không tìm thấy, chắc chắn sau hữu hạn bước sẽ đạt $L \le 0$ (`lo > hi`) và vòng lặp dừng (ngay cả với kho rỗng `hi = -1`, không vào vòng lặp).

## 5. Số lần xét nhiều nhất và Big-O

- **Số lần xét nhiều nhất với $n$ mã** ($n \ge 1$): sau mỗi lần xét, kích thước đoạn tìm giảm từ $n$ xuống tối đa $\lfloor n / 2 \rfloor$, nên số lần xét tối đa là $\lfloor \log_2 n \rfloor + 1$ (hoặc $\lceil \log_2(n + 1) \rceil$).
  - Với $n = 7$: $\lfloor \log_2 7 \rfloor + 1 = 3$ lần xét (khớp `3` lần ở phần chạy tay).
  - Với $n = 9.000$: $\lfloor \log_2 9000 \rfloor + 1 = 13 + 1 = 14$ lần xét (khớp ngưỡng `<= 14` của Bẫy 5; đạt `4/4 mục đạt` trong `kiem_tra.py`).
- **Độ phức tạp Big-O theo số sản phẩm $n$**:
  - `find_item(items, code)`: Thời gian $O(\log n)$ (mỗi bước chia đôi đoạn đóng `[lo, hi]`), bộ nhớ phụ $O(1)$.
  - `insert_position(items, code)`: Thời gian $O(\log n)$, bộ nhớ phụ $O(1)$.
  - `add_item(items, code, name)`: Thời gian tìm vị trí và kiểm tra trùng là $O(\log n)$, nhưng bước `items.insert(pos, ...)` phải dịch chuyển các phần tử bên phải sang 1 ô nên tổng thời gian xấu nhất là $O(n)$; bộ nhớ phụ $O(1)$ ngoài phần tử mới được thêm vào `items`.
