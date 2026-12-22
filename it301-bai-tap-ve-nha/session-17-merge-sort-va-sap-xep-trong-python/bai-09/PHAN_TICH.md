# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `merge_sort_by` | `items: list[T]`, `key: hàm T -> khóa có thể so sánh` | List mới chứa mọi phần tử xếp tăng theo khóa | Mảng rỗng/một phần tử trả list mới rỗng hoặc một phần tử; không thay đổi `items`; các khóa bằng nhau giữ thứ tự cũ |
| `sort_trips` | `trips: list[tuple]` gồm `(mã, giờ, giá, đánh giá)`, `criterion: str` | List chuyến mới theo tiêu chí chuẩn hóa | Tiêu chí sai: chuỗi `Tiêu chí không hợp lệ: <chuẩn hóa>`; list rỗng/xét một chuyến vẫn trả list mới |
| `summary` | `trips: list[tuple]`, `criterion: str` | Chuỗi `"<tiêu chí>: mã1, mã2, ..."` | Tiêu chí sai theo quy tắc trên; `trips=[]` trả `Không có chuyến` |

## 2. Giải thuật merge_sort_by và lưu đồ

1. Nếu độ dài `items` <= 1, trả một list mới.
2. Tìm `mid = len(items) // 2`, chia `items` thành hai nửa.
3. Gọi đệ quy `merge_sort_by` cho hai nửa.
4. Dùng hai con trỏ `i`, `j` bắt đầu ở đầu hai nửa đã xếp.
5. Mỗi bước, so sánh `key(left[i])` với `key(right[j])`.
6. Nếu khóa bên trái nhỏ hơn hoặc bằng, lấy phần tử bên trái trước; dòng `<=` bảo đảm tính ổn định cho khóa bằng nhau.
7. Khi một nửa hết, nối phần còn lại của nửa kia.
8. Trả list `merged`; không ghi lên `items`.

Lưu đồ:
`n < = 1 -> tạo kết quả`  
`n > 1 -> chia đôi -> xếp nửa trái -> xếp nửa phải -> trộn có <= -> trả kết quả`.

## 3. Chiều giảm mà vẫn ổn định

Dùng khóa `-trip[3]` biến chiều giảm thành chiều tăng của khóa âm:
- `FT108`: 4.9 -> -4.9
- `FT101`, `FT102`, `FT103`, `FT105`, `FT110`: 4.6/4.8 tương ứng

Ba chuyến 4.6 giữ thứ tự mở bán `FT105, FT103, FT110` vì quy tắc `<=` lấy bên trái trước. Cách đổi dấu chỉ làm 4.6 thành cùng -4.6 và không đảo thứ tự.

Nếu đổi dấu khóa rồi dùng `sort()`/đảo kết quả sẽ không đúng: xếp tăng rồi đảo cả list làm ba chuyến 4.6 thành `FT110, FT103, FT105`. Vì vậy không dùng `reverse()` hay đảo lát cắt.

## 4. Cây chia và các lần trộn (giá tăng)

Danh sách gốc: `FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)`.

Cây chia:
- `6 -> [3][3]`
- `3 -> [1][2]`; `[2] -> [1][1]`
- nửa hai: `3 -> [1][2]`; `[2] -> [1][1]`

Các lần trộn:
1. `FT105(290)` với `FT101(250)`, `FT108(290)` -> `FT101, FT105, FT108`
2. `FT103(250)` với `FT102(310)`, `FT110(275)` -> `FT103, FT110, FT102`
3. Trộn hai nửa: `FT101, FT105, FT108` và `FT103, FT110, FT102`
   - kết quả `FT101, FT103, FT110, FT105, FT108, FT102`.

Các giá bằng nhau trong nửa phải và nửa trái giữ thứ tự tương ứng.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `"  Giờ Sớm "` | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` | Đạt, `5 passed` |
| `"giá tăng"` trên 6 chuyến | `giá tăng: FT101, FT103, FT110, FT105, FT108, FT102` | Đạt |
| `"đánh giá cao"` | `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` | Đạt |
| `" Rẻ "` | `Tiêu chí không hợp lệ: rẻ` | Đạt |
| `[]`, `"giờ sớm"` | `Không có chuyến` | Đạt |
| Một chuyến và 20.000 chuyến | List mới một phần tử; xếp giá đúng dưới 2 giây | Đạt |

## 6. Độ phức tạp

Với `n` chuyến: `sort_trips` gọi hàm ghép khóa O(1) và `merge_sort_by`:
- Thời gian: `O(n log n)`, trường hợp tốt/trung bình/xấu nhất.
- Bộ nhớ phụ: `O(n)` vì tạo các list nửa và list trộn; độ sâu đệ quy `O(log n)`.
- Với `n=20.000`, cận trên số phép so sánh của Merge sort khoảng `n ceil(log2 n) = 20.000 x 15 = 300.000`; số thực gần `278.000` đến `300.000`.
- Insertion sort trường hợp xấu nhất cần khoảng `n(n-1)/2 = 199.990.000` phép so sánh, nên Merge sort cải thiện mạnh hơn 665 lần.
