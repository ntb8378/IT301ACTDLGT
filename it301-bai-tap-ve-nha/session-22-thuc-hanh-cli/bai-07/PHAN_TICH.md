# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá sản phẩm | Không nhập thêm | `Giá (nghìn đồng): <ds>` và `Có <n> sản phẩm` | Danh sách rỗng: `Có 0 sản phẩm` |
| 2. Chọn giải pháp | `1` hoặc `2` (`str`) | `Đang dùng giải pháp <1 hoặc 2>` | Nhập sai → `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 3. Đếm cho một mã giảm giá | `Mã giảm giá` (`str`, số nguyên `1..100000`) | `Mã <giá trị>: <c> cách ghép` | Bẫy 1 (3 món `120`): mã `240` → `3` cách, mã `200` → `7` cách; Bẫy 2 (1 món `50`): mã `100` → `0` cách; Bẫy 3 (rỗng / 1 món): `0` cách; Bẫy 4: 2 giải pháp giống hệt trên 300 bộ; Bẫy 5: Giải pháp 2 xử lý 200.000 món trong ≤ 2 giây; sai mã → `Lỗi: Mã giảm giá phải là số nguyên từ 1 đến 100000` |
| 4. Đếm cho nhiều mã | Chuỗi mã cách nhau bởi `;` (bỏ phần rỗng) | Mỗi mã một dòng `Mã <giá trị>: <c> cách ghép` dùng giải pháp đang chọn | Chuỗi rỗng/chỉ `;` → `Lỗi: Chưa nhập mã giảm giá nào`; mã thứ `k` sai → `Lỗi: Mã thứ <k>: Mã giảm giá phải là số nguyên từ 1 đến 100000` |
| 5. Đo so sánh hai giải pháp | Không nhập thêm (`sizes = (500, 1000, 2000)`, `voucher = 300`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Hai giải pháp chạy trên cùng dữ liệu ngẫu nhiên hạt giống `22` |
| 6. Thoát | Không nhập thêm | `Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo prices = make_prices() (10 giá mẫu), count_fn = choose("2") (mặc định Giải pháp 2).
2. Lặp vô hạn:
   a. Gọi show_menu() in 6 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. choice == "1": in danh sách giá và "Có <len(prices)> sản phẩm".
   d. choice == "2": in menu phụ (1, 2), đọc lựa chọn, gọi choose(w) -> cập nhật count_fn và in "Đang dùng giải pháp <w>", hoặc "Lỗi: ...".
   e. choice == "3": đọc mã, gọi check_voucher rồi count_fn(prices, voucher) -> "Mã <v>: <c> cách ghép", hoặc "Lỗi: ...".
   f. choice == "4": đọc chuỗi mã, gọi count_many(count_fn, prices, text) -> in từng dòng, hoặc "Lỗi: ...".
   g. choice == "5": gọi benchmark() và in bảng ms.
   h. choice == "6": in "Tạm biệt!" và thoát.
   i. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 (`count_pairs_v1` — thử mọi cặp `i < j`)**:
  - **Ý tưởng**: Duyệt hai vòng lặp lồng nhau với mọi `0 <= i < j < n`; mỗi cặp có `prices[i] + prices[j] == voucher` thì tăng biến đếm lên 1.
  - **Hình trên dữ liệu mẫu với mã `200`** (`[120, 80, 200, 120, 150, 50, 80, 120, 170, 100]`):
    - Ba vị trí giá `120` (chỉ số `0, 3, 7`) ghép với hai vị trí giá `80` (chỉ số `1, 6`) cho $3 \times 2 = 6$ cặp: `(0,1), (0,6), (1,3), (3,6), (1,7), (6,7)`.
    - Cộng thêm cặp `(4, 5)` ứng với `150 + 50 = 200` → tổng **7 cách ghép**.
  - **Mã giả**:
    ```text
    total <- 0
    với i từ 0 đến n - 1:
        với j từ i + 1 đến n - 1:
            nếu prices[i] + prices[j] == voucher: total <- total + 1
    trả total
    ```

- **Giải pháp 2 (`count_pairs_v2` — bảng băm duyệt một lượt)**:
  - **Ý tưởng**: Duyệt `prices` đúng một lượt từ trái sang phải. Từ điển `seen_counts` lưu `giá -> số sản phẩm có giá đó đã gặp trước vị trí hiện tại`.
  - **Vì sao tra trước rồi mới ghi và cộng thêm `seen_counts.get(voucher - price, 0)`?**
    - Mọi sản phẩm đã ghi trong `seen_counts` đều nằm ở chỉ số `i < j` (đứng trước `price` hiện tại ở vị trí `j`).
    - Khi xét sản phẩm `price`, số sản phẩm đứng trước có thể ghép thành `voucher` chính xác là số lượng `need = voucher - price` đã xuất hiện trước đó (`seen_counts.get(need, 0)`), nên ta cộng trực tiếp số lượng này vào `total` trong $O(1)$.
    - Phải **tra trước rồi mới ghi** `seen_counts[price] += 1` để sản phẩm hiện tại không bao giờ tự đếm chính nó (Bẫy 2) và mỗi cặp `(i, j)` với `i < j` được đếm đúng **một lần** tại bước `j`.
  - **Mã giả**:
    ```text
    seen_counts <- {}; total <- 0
    với mỗi price trong prices:
        total <- total + seen_counts.get(voucher - price, 0)
        seen_counts[price] <- seen_counts.get(price, 0) + 1
    trả total
    ```

## 4. Chạy tay giải pháp 2 với mã 240

| Giá đang xét | Giá cần tìm (`240 - giá`) | Cộng thêm | Tổng số cách | Từ điển sau bước |
|---|---|---|---|---|
| `120` | `120` | `0` | `0` | `{120: 1}` |
| `80` | `160` | `0` | `0` | `{120: 1, 80: 1}` |
| `200` | `40` | `0` | `0` | `{120: 1, 80: 1, 200: 1}` |
| `120` | `120` | `1` | `1` | `{120: 2, 80: 1, 200: 1}` |
| `150` | `90` | `0` | `1` | `{120: 2, 80: 1, 200: 1, 150: 1}` |
| `50` | `190` | `0` | `1` | `{120: 2, 80: 1, 200: 1, 150: 1, 50: 1}` |
| `80` | `160` | `0` | `1` | `{120: 2, 80: 2, 200: 1, 150: 1, 50: 1}` |
| `120` | `120` | `2` | `3` | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1}` |
| `170` | `70` | `0` | `3` | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1}` |
| `100` | `140` | `0` | `3` | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1, 100: 1}` |

Kết quả trả về: `3` cách ghép (đúng bằng $\binom{3}{2} = 3$).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 (`count_pairs_v1`) | Giải pháp 2 (`count_pairs_v2`) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n)$ trung bình |
| Bộ nhớ phụ (Big-O) | $O(1)$ | $O(u)$ với $u \le n$ là số mức giá khác nhau |
| Độ dễ đọc | Rất dễ đọc | Ngắn gọn, dễ đọc (chỉ 1 vòng `for`) |
| Dễ bảo trì | Cao | Cao, không phụ thuộc thứ tự mảng |
| Phù hợp bối cảnh | Không phù hợp gian hàng lớn (200.000 món tốn ~20 tỷ cặp) | Rất phù hợp (200.000 món xong trong phần nhỏ của giây) |

Bảng số đo chức năng 5 (`sizes = (500, 1000, 2000)`, `voucher = 300`, hạt giống `22`):

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 500 | 6.3 | 0.08 |
| 1000 | 25.3 | 0.14 |
| 2000 | 101.5 | 0.27 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`).

- **Tỉ lệ thời gian khi $n$ gấp đôi**:
  - Giải pháp 1: `6.3 → 25.3 → 101.5 ms` (tăng đúng **~4,0 lần** mỗi khi $n$ gấp đôi, khớp $O(n^2)$).
  - Giải pháp 2: `0.08 → 0.14 → 0.27 ms` (tăng **~1,75 – 1,93 lần** mỗi khi $n$ gấp đôi, khớp tuyến tính $O(n)$).

## 6. Lựa chọn

Chọn **Giải pháp 2 (`count_pairs_v2`)** làm giải pháp mặc định cho Sendo vì đạt tốc độ $O(n)$ trung bình (ở $n = 2.000$ đã nhanh hơn Giải pháp 1 gần **376 lần**), xử lý mượt 200.000 sản phẩm trong dưới 2 giây mà kết quả luôn trùng khớp 100% với vét cạn trên cả dữ liệu nhiều giá trùng.
