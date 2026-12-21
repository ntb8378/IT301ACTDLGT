
# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | Lựa chọn thuật toán `1`, `2` hoặc `3` (`str`) | Danh sách sản phẩm dạng `<MÃ> \| <Tên> \| <Giá> nghìn` theo giá tăng dần (cùng giá thì mã nhỏ trước), cuối cùng in `Số phép so sánh: <k>` | Bẫy 1 (`DMX101`, `DMX102` cùng `690`): `DMX101` luôn đứng trước ở cả 3 thuật toán; Bẫy 2 & 5: danh sách gốc không đổi, đếm đúng `4950/99/99` (đã xếp) và `4950/4950/4950` (ngược); chọn ngoài `1–3`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm | `Mã sản phẩm` (`DMX` + 3 chữ số, không phân biệt hoa thường), `Tên sản phẩm` (`str` khác rỗng), `Giá (nghìn đồng)` (`int` trong `[10, 100000]`) | `Đã thêm <MÃ>` | Bẫy 3 (không đổi danh sách khi lỗi): sai mã → `Lỗi: Mã phải có dạng DMX và 3 chữ số`; trùng mã → `Lỗi: Mã đã có: <MÃ>`; tên trống → `Lỗi: Tên sản phẩm không được để trống`; giá ngoài `[10, 100000]` hoặc không phải số nguyên → `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian ba thuật toán | Không nhập thêm (`n = 500, 1000, 2000`, `random.Random(5)`) | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` | Bẫy 4: dữ liệu dựng trước khi tính giờ, mỗi thuật toán chạy trên bản sao độc lập cùng đầu vào |
| 4. Thoát | Không nhập thêm | `Tạm biệt!` rồi kết thúc vòng lặp | Menu chính chọn ngoài `1–4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

```text
1. Khởi tạo products = make_products() (5 sản phẩm mẫu).
2. Lặp vô hạn:
   a. Gọi show_menu() in 4 chức năng chính.
   b. Đọc choice = input("Chọn chức năng (1-4): ").strip().
   c. choice == "1": in menu phụ (1. Selection sort, 2. Bubble sort, 3. Insertion sort) và đọc alg_choice.
      - Nếu hợp lệ (1..3): gọi sort_products(products, ALGORITHMS[int(alg_choice)-1]), in từng sản phẩm và "Số phép so sánh: <k>".
      - Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.".
   d. choice == "2": đọc mã, tên, giá; gọi add_product(...); thành công in "Đã thêm <MÃ>", lỗi ValueError in "Lỗi: <thông báo>".
   e. choice == "3": gọi bench((500, 1000, 2000)) và in bảng ms của 3 thuật toán.
   f. choice == "4": in "Tạm biệt!" và thoát vòng lặp.
   g. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.".
```

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu mẫu ban đầu (`DMX104=1290`, `DMX101=690`, `DMX107=890`, `DMX102=690`, `DMX110=2190`), quy ước `A < B` khi `giá_A < giá_B` hoặc (`giá_A == giá_B` và `mã_A < mã_B`):

1. **Selection sort**:
   - `i = 0`: tìm nhỏ nhất trong `1..4` (4 so sánh) → đổi `DMX104(1290)` với `DMX101(690)` → `[690(101), 1290(104), 890(107), 690(102), 2190(110)]`.
   - `i = 1`: tìm nhỏ nhất trong `2..4` (3 so sánh) → đổi `1290(104)` với `690(102)` → `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`.
   - `i = 2`: tìm nhỏ nhất trong `3..4` (2 so sánh) → `890(107)` giữ nguyên.
   - `i = 3`: so sánh `1290(104)` với `2190(110)` (1 so sánh) → giữ nguyên.
   - **Tổng số phép so sánh**: $4 + 3 + 2 + 1 = 10$.

2. **Bubble sort (có cờ dừng sớm)**:
   - Lượt 0 (`j = 0..3`, 4 so sánh): đưa `1290` qua `690(101)`, `890`, `690(102)` (3 lần đổi, dừng trước `2190`), `swapped = True` → `[690(101), 890(107), 690(102), 1290(104), 2190(110)]`.
   - Lượt 1 (`j = 0..2`, 3 so sánh): đổi `890(107)` với `690(102)`, `swapped = True` → `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`.
   - Lượt 2 (`j = 0..1`, 2 so sánh): không có cặp nào đổi chỗ → `swapped = False` → dừng sớm!
   - **Tổng số phép so sánh**: $4 + 3 + 2 = 9$.

3. **Insertion sort**:
   - `i = 1` (`690(101)`): so với `1290(104)` (1 so sánh, dời `1290`) → `[690(101), 1290(104), 890(107), 690(102), 2190(110)]`.
   - `i = 2` (`890(107)`): so với `1290(104)` (đúng, dời), so với `690(101)` (sai → dừng) → 2 so sánh → `[690(101), 890(107), 1290(104), 690(102), 2190(110)]`.
   - `i = 3` (`690(102)`): so với `1290`, `890` (dời), so với `690(101)` (cùng giá, `DMX102` không nhỏ hơn `DMX101` → dừng) → 3 so sánh → `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`.
   - `i = 4` (`2190(110)`): so với `1290(104)` (sai → dừng) → 1 so sánh.
   - **Tổng số phép so sánh**: $1 + 2 + 3 + 1 = 7$.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 19.8 | 22.3 | 8.9 |
| 1000 | 80.0 | 94.5 | 39.1 |
| 2000 | 321.0 | 388.7 | 151.0 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`), dữ liệu ngẫu nhiên `random.Random(5)`.

## 5. Nhận xét

- **Tỉ lệ tăng khi $n$ gấp đôi**:
  - `500 → 1000`: Selection tăng $\approx 4{,}04\times$, Bubble tăng $\approx 4{,}24\times$, Insertion tăng $\approx 4{,}39\times$.
  - `1000 → 2000`: Selection tăng $\approx 4{,}01\times$, Bubble tăng $\approx 4{,}11\times$, Insertion tăng $\approx 3{,}86\times$.
  - Cả ba thuật toán đều có thời gian tăng **khoảng 4 lần** khi $n$ tăng gấp đôi, phù hợp đúng với độ phức tạp $\Theta(n^2)$ trên dữ liệu ngẫu nhiên (trong đó Insertion sort nhanh nhất vì trung bình chỉ xét nửa đoạn đã sắp và không hoán đổi cặp liên tục như Bubble sort).
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?**
  - Thời gian chạy (ms) phụ thuộc mạnh vào tốc độ CPU, tải nền hệ điều hành, phiên bản trình thông dịch Python và chi phí hằng số của từng phép gán.
  - Số phép so sánh là đại lượng **độc lập với máy đo** và ổn định giữa các lần chạy, phản ánh trực tiếp bản chất tăng trưởng của thuật toán (ví dụ 4.950 vs 99 trên dữ liệu đã xếp sẵn).
