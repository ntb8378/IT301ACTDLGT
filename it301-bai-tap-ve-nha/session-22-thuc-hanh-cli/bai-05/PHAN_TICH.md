# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không nhập thêm | Mỗi món `<stt>. <mã> \| <tên> \| <giá>`, cuối cùng `Có <n> phụ kiện` | Danh mục rỗng: `Có 0 phụ kiện` |
| 2. Ghép vừa đúng ngân sách | `Ngân sách` (`str`, số nguyên `1000..50000000`, cho phép dấu `.`) | `<ngân sách>: <cặp>, <s> bước` (món rẻ trước) | Bẫy 1 (`180.000đ`): `không có hai món nào vừa đúng, 7 bước`; Bẫy 2 (`500.000đ`): `FS207 Cáp sạc nhanh (250.000đ) + FS209 Giá đỡ điện thoại (250.000đ), 7 bước`; rỗng / 1 món: `0 bước`; Bẫy 5: 300.000 món ≤ 2 giây, `s <= n - 1` |
| 3. Ghép sát ngân sách nhất | `Ngân sách` (`str`, `1000..50000000`) | `<ngân sách>: <cặp>, còn dư <số_tiền>` | Bẫy 3 (tổng bằng ngân sách: còn dư `0đ`; nhỏ hơn tổng 2 món rẻ nhất / rỗng / 1 món): `<ngân sách>: không đủ mua hai món`; sai tiền → `Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000` |
| 4. Thêm phụ kiện | `Giá`, `Mã` (`FS` + 3 chữ số), `Tên` (`1..40` ký tự) | `Đã thêm <mã> ở vị trí <i>` (từ 1), chèn giữ xếp theo `(giá, mã)` | Bẫy 4 (`FS208`, `250.000đ`): đứng vị trí 4 giữa `FS207` và `FS209`; trùng mã → `Lỗi: Mã phụ kiện đã có: <mã>`; sai mã → `Lỗi: Mã phụ kiện phải có dạng FS và 3 chữ số`; sai tên → `Lỗi: Tên phụ kiện phải có từ 1 đến 40 ký tự`; sai giá → `Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000` |
| 5. Thoát | Không nhập thêm | `Danh mục có <n> phụ kiện. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo catalog = make_catalog() (8 món đã xếp) và codes = {item[1] for item in catalog}.
2. Lặp vô hạn:
   a. Gọi show_menu() in 5 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip().
   c. choice == "1": in từng phụ kiện và "Có <len(catalog)> phụ kiện".
   d. choice == "2": đọc ngân sách -> check_amount -> exact_pair -> in kết quả kèm số bước, hoặc "Lỗi: ...".
   e. choice == "3": đọc ngân sách -> check_amount -> closest_pair -> in kết quả kèm "còn dư ..." hoặc "không đủ mua hai món", hoặc "Lỗi: ...".
   f. choice == "4": đọc giá, mã, tên -> add_item -> "Đã thêm <mã> ở vị trí <pos + 1>", hoặc "Lỗi: ...".
   g. choice == "5": in "Danh mục có <len(catalog)> phụ kiện. Tạm biệt!" và thoát.
   h. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. Các bước, lưu đồ của exact_pair; chạy tay

**Các bước của `exact_pair(catalog, budget)`**:
- **B1**: Khởi tạo `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- **B2**: Trong khi `lo < hi`: tăng `steps += 1`, tính `total = catalog[lo][0] + catalog[hi][0]`.
- **B3**: Nếu `total == budget` → trả `((catalog[lo], catalog[hi]), steps)`.
- **B4**: Nếu `total < budget` → `lo += 1`; ngược lại → `hi -= 1`.
- **B5**: Khi `lo >= hi`, trả `(None, steps)`.

```mermaid
flowchart TD
    S([Bắt đầu exact_pair]) --> I[lo=0, hi=n-1, steps=0]
    I --> W{lo < hi?}
    W -- Không --> NF([Trả None, steps])
    W -- Có --> T[steps += 1; total = giá lo + giá hi]
    T --> C1{total == budget?}
    C1 -- Có --> F([Trả món lo, món hi, steps])
    C1 -- Không --> C2{total < budget?}
    C2 -- Có --> L[lo += 1] --> W
    C2 -- Không --> H[hi -= 1] --> W
```

Danh mục mẫu: `0: FS204(90k), 1: FS201(150k), 2: FS207(250k), 3: FS209(250k), 4: FS203(390k), 5: FS206(490k), 6: FS202(650k), 7: FS205(890k)`.

**Chạy tay ngân sách `800.000đ`**:

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | `0` (90.000) | `7` (890.000) | `980.000` | `> 800.000` | `hi = 6` |
| 2 | `0` (90.000) | `6` (650.000) | `740.000` | `< 800.000` | `lo = 1` |
| 3 | `1` (150.000) | `6` (650.000) | `800.000` | `== 800.000` | Trả `((FS201, FS202), 3)` |

**Chạy tay ngân sách `180.000đ`**:

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | `0` (90.000) | `7` (890.000) | `980.000` | `> 180.000` | `hi = 6` |
| 2 | `0` (90.000) | `6` (650.000) | `740.000` | `> 180.000` | `hi = 5` |
| 3 | `0` (90.000) | `5` (490.000) | `580.000` | `> 180.000` | `hi = 4` |
| 4 | `0` (90.000) | `4` (390.000) | `480.000` | `> 180.000` | `hi = 3` |
| 5 | `0` (90.000) | `3` (250.000) | `340.000` | `> 180.000` | `hi = 2` |
| 6 | `0` (90.000) | `2` (250.000) | `340.000` | `> 180.000` | `hi = 1` |
| 7 | `0` (90.000) | `1` (150.000) | `240.000` | `> 180.000` | `hi = 0` → dừng (`0 < 0` sai), trả `(None, 7)` |

## 4. Vì sao bỏ được một món

- **Khi `total < budget`**: Mọi món còn lại có thể ghép với `lo` đều có giá $\le \text{giá}[hi]$, nên ghép `lo` với bất kỳ món nào trong đoạn `[lo + 1, hi]` cũng cho tổng $\le \text{giá}[lo] + \text{giá}[hi] < \text{budget}$. Do đó món ở `lo` không thể đạt tới `budget` (hoặc không thể tạo cặp lớn hơn với giá cao hơn trong `closest_pair`) nên loại bỏ `lo += 1`.
- **Khi `total > budget`**: Mọi món còn lại có thể ghép với `hi` đều có giá $\ge \text{giá}[lo]$, nên ghép `hi` với bất kỳ món nào trong `[lo, hi - 1]` cũng có tổng $\ge \text{total} > \text{budget}$. Món ở `hi` không hợp lệ với mọi lựa chọn còn lại nên loại bỏ `hi -= 1`.
- **Tính chất bắt buộc của danh mục**: Danh mục phải **được xếp tăng dần theo giá** để `lo` luôn là món rẻ nhất và `hi` luôn là món đắt nhất trong đoạn `[lo, hi]`.

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

- **Khi nào ghi kỷ lục?** Khi `total = catalog[lo][0] + catalog[hi][0] <= budget` và `total > best_total`: cập nhật `best_total = total` và `best_pair = (catalog[lo], catalog[hi])`. (Dùng `>` chứ không `>=` để nhiều cặp cùng tổng thì giữ cặp gặp trước.)
- **Khi `total <= budget` thì dịch con trỏ nào và vì sao?**
  - Nếu `total == budget`: trả ngay `best_pair` vì không có tổng nào sát `budget` hơn.
  - Nếu `total < budget`: tăng **`lo += 1`** để tìm tổng lớn hơn (vì giảm `hi` chỉ làm tổng nhỏ đi nữa, không thể cải thiện kỷ lục `best_total`; hơn nữa mọi cặp `(lo, k)` với `k < hi` đều nhỏ hơn hoặc bằng `total <= best_total`).

**Chạy tay `closest_pair` với ngân sách `1.000.000đ`**:

| Bước | lo | hi | Tổng | So với 1.000.000đ | Kỷ lục (`best_total`, `best_pair`) | Dịch |
|---|---|---|---|---|---|---|
| 1 | `0` (90k) | `7` (890k) | `980.000` | `<= 1.000.000` | `980.000`, `(FS204, FS205)` | `lo = 1` |
| 2 | `1` (150k) | `7` (890k) | `1.040.000` | `> 1.000.000` | `980.000`, `(FS204, FS205)` | `hi = 6` |
| 3 | `1` (150k) | `6` (650k) | `800.000` | `<= 1.000.000` (`< 980k`) | `980.000`, `(FS204, FS205)` | `lo = 2` |
| 4 | `2` (250k) | `6` (650k) | `900.000` | `<= 1.000.000` (`< 980k`) | `980.000`, `(FS204, FS205)` | `lo = 3` |
| 5 | `3` (250k) | `6` (650k) | `900.000` | `<= 1.000.000` (`< 980k`) | `980.000`, `(FS204, FS205)` | `lo = 4` |
| 6 | `4` (390k) | `6` (650k) | `1.040.000` | `> 1.000.000` | `980.000`, `(FS204, FS205)` | `hi = 5` |
| 7 | `4` (390k) | `5` (490k) | `880.000` | `<= 1.000.000` (`< 980k`) | `980.000`, `(FS204, FS205)` | `lo = 5` → dừng, trả `(FS204, FS205)` |

## 6. Big-O

Gọi $n$ là số phụ kiện trong danh mục `catalog`:
- **`exact_pair` và `closest_pair`**: Thời gian $O(n)$ (mỗi vòng lặp tiến `lo` hoặc lùi `hi` 1 bước, tối đa $n - 1$ bước); bộ nhớ phụ $O(1)$.
- **`add_item`**: Tìm vị trí chèn bằng `bisect_left` mất $O(\log n)$, kiểm tra mã trùng trong `codes` mất $O(1)$ trung bình, nhưng `catalog.insert(pos, entry)` phải dịch chuyển phần tử mất $O(n)$ xấu nhất → tổng thời gian $O(n)$; bộ nhớ phụ $O(1)$.
- **So với bản cũ thử mọi cặp**: Thử mọi cặp tốn $O(n^2)$ (với 300.000 phụ kiện là $\approx 4{,}5 \times 10^{10}$ phép tính, mất nhiều phút/giờ), trong khi hai con trỏ chỉ tốn $O(n)$ (xong dưới 2 giây) và không tốn thêm bộ nhớ.
