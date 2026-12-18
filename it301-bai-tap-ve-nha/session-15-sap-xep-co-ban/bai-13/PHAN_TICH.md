# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices`: `list[int \| float]` không rỗng; `k`: `int` (`1 <= k <= len(prices)`) | Giá trị thấp thứ `k` (kiểu số như phần tử trong `prices`) | Bẫy 1 (giá trùng): tính mỗi phần tử riêng nên trả đúng giá trị tại hạng `k`; Bẫy 4: tạo bản sao `list(prices)` nên không làm thay đổi `prices` |
| `kth_cheapest_v2` | `prices`: `list[int \| float]` không rỗng; `k`: `int` (`1 <= k <= len(prices)`) | Kết quả giống hệt `kth_cheapest_v1` | Xử lý hệt `kth_cheapest_v1` và đạt Bẫy 5 (5.000 món × 100 lần với `k = 3` trong < 2 giây) |
| `reference_line` | `prices`: `list`; `k`: `int` | `"Giá thấp thứ <k>: <giá> nghìn"` | Bẫy 3 (`prices` rỗng, kiểm tra trước): `"Không có sản phẩm"`; Bẫy 2 (`k < 1` hoặc `k > len(prices)` hoặc sai kiểu): `"k phải từ 1 đến <len(prices)>"` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

**Ý tưởng (Insertion sort toàn bộ bản sao)**: Tạo bản sao `work = list(prices)`, dùng thuật toán **sắp xếp chèn (Insertion sort)** sắp xếp tăng dần toàn bộ `work` từ đầu đến cuối, rồi trả về `work[k - 1]`. Không làm biến đổi `prices` gốc và không dùng `sort()`, `sorted()`.

**Minh họa trên ví dụ mục 1** (`prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`):
Sau khi chạy Insertion sort đầy đủ từ `i = 1` đến `i = 8`, `work` trở thành `[75, 99, 99, 129, 149, 199, 259, 389, 459]`, và phần tử `work[2]` là `99`.

**Giải thuật từng bước**:
- **B1**: Sao chép `work = list(prices)`.
- **B2**: Lặp `i` từ `1` đến `len(work) - 1`: gán `key = work[i]`, `j = i - 1`.
- **B3**: Trong khi `j >= 0` và `work[j] > key`: dời `work[j + 1] = work[j]` và giảm `j` đi `1`.
- **B4**: Đặt `work[j + 1] = key`.
- **B5**: Sau khi kết thúc vòng lặp `i`, trả về `work[k - 1]`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

**Ý tưởng (Partial selection sort — chọn `k` lượt đầu)**: Tạo bản sao `work = list(prices)`, chạy thuật toán **sắp xếp chọn (Selection sort)** nhưng **dừng ngay sau `k` lượt đầu**. Ở lượt `i` (`0 <= i < k`), tìm phần tử nhỏ nhất trong đoạn chưa sắp `work[i..n-1]` và đổi chỗ về `work[i]`; sau `k` lượt, `work[0..k-1]` là `k` giá nhỏ nhất đã tăng dần nên trả về `work[k - 1]`.

**Minh họa trên ví dụ mục 1** (`prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`):
- Lượt 0: tìm nhỏ nhất là `75` đưa về đầu → `[75, 99, 149, 389, 129, 99, 459, 259, 199]`.
- Lượt 1: nhỏ nhất đoạn còn lại là `99` (đã ở vị trí 1) → giữ nguyên.
- Lượt 2: tìm nhỏ nhất đoạn `2..8` là `99` (ở vị trí 5) đổi về vị trí 2 → `[75, 99, 99, 389, 129, 149, 459, 259, 199]`.
- Dừng và trả `work[2] = 99` mà không cần sắp xếp 6 phần tử còn lại.

**Giải thuật từng bước**:
- **B1**: Sao chép `work = list(prices)`, đặt `n = len(work)`.
- **B2**: Lặp `i` từ `0` đến `k - 1`: đặt `min_idx = i`.
- **B3**: Lặp `j` từ `i + 1` đến `n - 1`: nếu `work[j] < work[min_idx]` thì cập nhật `min_idx = j`.
- **B4**: Nếu `min_idx != i`, hoán đổi `work[i]` và `work[min_idx]`.
- **B5**: Sau `k` lượt, trả về `work[k - 1]`.

## 4. Số phép so sánh và số đo

Công thức số phép so sánh theo $n$ và $k$:
- **Giải pháp 1 (Insertion sort)**: tốt nhất $n - 1$ (đã tăng sẵn), trung bình trên dữ liệu ngẫu nhiên $\approx \frac{n(n - 1)}{4} + (n - 1) \approx \frac{n^2}{4}$, xấu nhất $\frac{n(n - 1)}{2}$.
- **Giải pháp 2 (Partial selection sort)**: luôn thực hiện đúng $\sum_{i=0}^{k-1} (n - 1 - i) = k \cdot n - \frac{k(k + 1)}{2}$ phép so sánh (với $k = 3$ là $3n - 6$).

Kiểm chứng bằng biến đếm và `timeit` trên dữ liệu ngẫu nhiên `random.Random(13)` với `k = 3`:

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 251.642 | 2.994 | 19.25 | 0.13 |
| 2.000 | 983.339 | 5.994 | 76.09 | 0.23 |
| 4.000 | 4.011.280 | 11.994 | 311.26 | 0.44 |

*(Kiểm chứng công thức GP2: $3\times 1000 - 6 = 2.994$; $3\times 2000 - 6 = 5.994$; $3\times 4000 - 6 = 11.994$ — khớp tuyệt đối. GP1 tăng gấp ~4 lần mỗi khi $n$ gấp đôi, khớp $\approx n^2/4$.)*

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`Windows-11-10.0.26300-SP0`).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Insertion sort toàn bộ) | Giải pháp 2 (Partial selection sort) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ trung bình/xấu nhất | $O(k \cdot n)$ (khi $k$ nhỏ hằng số như $k = 3$ là $O(n)$) |
| Bộ nhớ phụ (Big-O) | $O(n)$ (bản sao `work`) | $O(n)$ (bản sao `work`) |
| Kết quả đo (`n = 4.000, k = 3`) | 311.26 ms (~4 triệu so sánh) | 0.44 ms (11.994 so sánh, nhanh hơn ~700 lần) |
| Dễ đọc, dễ bảo trì | Dễ đọc | Rất dễ đọc và trực quan |
| Phù hợp bối cảnh | Không đạt Bẫy 5 (5.000 món × 100 lần mất ~50 giây) | Rất phù hợp (`k = 3`, gọi nhiều lần; 5.000 món × 100 lần chỉ tốn phần nhỏ của giây) |

## 6. Lựa chọn và lý do

- **Giải pháp được chọn cho `reference_line`**: Chọn **Giải pháp 2 (`kth_cheapest_v2`)** vì thực tế trang đăng bán dùng `k = 3` rất nhỏ so với hàng nghìn món trong danh mục; số phép so sánh giảm từ $\approx n^2/4$ xuống $3n - 6$, giúp 100 lần gọi liên tiếp trên 5.000 sản phẩm hoàn thành rất nhanh (dưới 2 giây).
- **Khi nào lựa chọn này không còn tốt?**
  1. Khi **$k$ lớn gần bằng $n$** (ví dụ tìm giá trung vị $k \approx n/2$ hoặc $k \approx n$): chi phí $O(k \cdot n)$ trở thành $O(n^2)$, còn tệ hơn sắp xếp nhanh $O(n \log n)$ (hoặc thuật toán Quickselect $O(n)$).
  2. Khi **cần tra cứu nhiều giá trị $k$ khác nhau trên cùng một danh mục** cố định: sắp xếp danh mục một lần (hoặc lưu bản đã sắp) rồi truy cập chỉ số $O(1)$ cho mỗi truy vấn sẽ tốt hơn chạy lại Partial selection sort $O(k \cdot n)$ mỗi lần.

## 7. Chạy tay (k = 3)

Dữ liệu đầu vào: `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`.

**Giải pháp 1 (Insertion sort toàn bộ):**
- Ban đầu: `[259, 99, 149, 389, 129, 99, 459, 75, 199]`
- Lượt `i = 1` (`key = 99`, 1 so sánh `259 > 99`): `[99, 259, 149, 389, 129, 99, 459, 75, 199]`
- Lượt `i = 2` (`key = 149`, 2 so sánh): `[99, 149, 259, 389, 129, 99, 459, 75, 199]`
- Lượt `i = 3` (`key = 389`, 1 so sánh): `[99, 149, 259, 389, 129, 99, 459, 75, 199]`
- Lượt `i = 4` (`key = 129`, 4 so sánh): `[99, 129, 149, 259, 389, 99, 459, 75, 199]`
- Lượt `i = 5` (`key = 99`, 5 so sánh): `[99, 99, 129, 149, 259, 389, 459, 75, 199]`
- Lượt `i = 6` (`key = 459`, 1 so sánh): `[99, 99, 129, 149, 259, 389, 459, 75, 199]`
- Lượt `i = 7` (`key = 75`, 7 so sánh): `[75, 99, 99, 129, 149, 259, 389, 459, 199]`
- Lượt `i = 8` (`key = 199`, 4 so sánh): `[75, 99, 99, 129, 149, 199, 259, 389, 459]`
- Kết quả `work[2] = 99`. Tổng số phép so sánh: $1 + 2 + 1 + 4 + 5 + 1 + 7 + 4 = 25$.

**Giải pháp 2 (Partial selection sort, dừng sau 3 lượt):**
- Ban đầu: `[259, 99, 149, 389, 129, 99, 459, 75, 199]`
- Lượt `i = 0` (tìm nhỏ nhất từ `0..8` là `75` tại vị trí 7, 8 so sánh; đổi chỗ `0` và `7`): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt `i = 1` (tìm nhỏ nhất từ `1..8` là `99` tại vị trí 1, 7 so sánh; không đổi chỗ): `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
- Lượt `i = 2` (tìm nhỏ nhất từ `2..8` là `99` tại vị trí 5, 6 so sánh; đổi chỗ `2` và `5`): `[75, 99, 99, 389, 129, 149, 459, 259, 199]`
- Kết quả `work[2] = 99`. Tổng số phép so sánh: $8 + 7 + 6 = 21$ (khớp $3\times 9 - 6 = 21$).
