# Phân tích và thiết kế: phiếu phản biện tự động

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `table_step` | `func`: hàm `(sales, k) -> list`; `table`: `list[((sales, k), expected)]` | `list[int]` (số thứ tự từ 1 các dòng không đạt, `[]` nếu đạt hết) | Bẫy 1: truyền `list(sales)` nên `table` gốc không bị sửa; Bẫy 2: nếu `func` ném ngoại lệ (như `ValueError` ở bản B) vẫn ghi dòng đó không đạt và chạy tiếp; `table` rỗng trả `[]` |
| `compare_step` | `func`, `brute`: hai hàm `(sales, k) -> list`; `cases`: `list[(sales, k)]` | `int` là số bộ mà `func` cho kết quả khác `brute` | Bẫy 1: truyền bản sao `list(sales)` cho cả `brute` và `func` nên `cases` gốc không hỏng; Bẫy 2: `func` báo lỗi cũng tính 1 bộ sai; `cases` rỗng trả `0` |
| `side_effect_step` | `func`: hàm cần kiểm tra; `table`: `list[((sales, k), expected)]` | `list[int]` (số thứ tự từ 1 các dòng mà list truyền vào bị thay đổi) | Bẫy 3: bắt được bản A dù kết quả đúng; Bẫy 5: vẫn bắt `try ... except` quanh lời gọi `func` rồi kiểm tra `probe_sales != sales` để không bỏ sót hàm sửa rồi mới báo lỗi |
| `decide` | `failed_rows`: `list[int]`; `wrong`: `int`; `total`: `int`; `changed_rows`: `list[int]` | `"giữ"`, `"sửa"` hoặc `"loại bỏ"` | Bẫy 3: kết quả đúng nhưng `changed_rows` khác rỗng → `"sửa"`; Bẫy 4: `wrong == 100, total == 200` → `"sửa"`, `wrong == 101, total == 200` → `"loại bỏ"` (`wrong * 2 > total`), `total == 0` và sạch → `"giữ"` |
| `review` | `name`: `str`; `func`, `brute`, `table`, `cases` | `list[str]` gồm đúng 5 dòng phiếu theo mẫu | Tự động phản ánh đúng mọi kết quả của B2, B3, tác dụng phụ và quyết định mà không làm hỏng `table` hay `cases` |

## 2. Bước 1: đọc hiểu bốn bản AI

| Bản | Từng dòng làm gì | Dự đoán vấp ở bước nào | Kết quả phiếu |
|---|---|---|---|
| A | Dòng 1: `sales.sort(reverse=True)` sắp xếp **tại chỗ** list đầu vào giảm dần. Dòng 2: trả `sales[:k]`. | Kết quả B2 và B3 sẽ đúng hết, nhưng **vấp ở kiểm tra tác dụng phụ** trên mọi list có $\ge 2$ phần tử chưa xếp (`dòng 4, 5, 6`) → `sửa`. | B2: `6/6`; B3: `0/200`; tác dụng phụ: `dòng 4, 5, 6`; quyết định: `sửa`. |
| B | Dòng 1–2: sao chép `rest = list(sales)`, tạo `result = []`. Dòng 3–6: lặp `k` lần, lấy `max(rest)`, thêm vào `result`, xóa khỏi `rest`. | Sẽ **vấp ở B2 (dòng 5: `k=5 > len([3,9])`) và B3** khi `k > len(sales)` vì `max([])` ném `ValueError`. | B2: `5/6 (dòng 5)`; B3: `54/200`; tác dụng phụ: `không`; quyết định: `sửa`. |
| C | Dòng 1: `sorted(sales)` xếp **tăng dần** rồi cắt `[-k:]` (lấy `k` phần tử cuối). | Sai thứ tự (tăng dần thay vì giảm dần) ở dòng 4, 5 và sai `[-0:]` ở dòng 6 → **vấp B2 (3 dòng) và B3 rất nặng (> 50%)** → `loại bỏ`. | B2: `3/6 (dòng 4, 5, 6)`; B3: `128/200`; tác dụng phụ: `không`; quyết định: `loại bỏ`. |
| D | Dòng 1: `sorted(sales, reverse=True)[:k]` tạo bản sao mới đã xếp giảm dần rồi cắt `k` phần tử đầu. | Qua sạch cả B2, B3 và không tác dụng phụ → `giữ`. | B2: `6/6`; B3: `0/200`; tác dụng phụ: `không`; quyết định: `giữ`. |

## 3. Bản C: dòng 3 của bảng và lát cắt [-0:]

- **Vì sao dòng 3 `(([5, 5, 5], 2), [5, 5])` vẫn đạt?**
  - `sorted([5, 5, 5])` cho `[5, 5, 5]`; lát cắt `[-2:]` lấy 2 phần tử cuối là `[5, 5]`. Vì tất cả các phần tử đều bằng `5`, thứ tự tăng dần hay giảm dần đều cho ra `[5, 5]`, nên lỗi xếp ngược chiều bị che lấp ở dòng test này.
- **`sorted(sales)[-0:]` trả về gì?**
  - Trong Python `-0 == 0`, nên `sorted(sales)[-0:]` tương đương `sorted(sales)[0:]` — trả về **toàn bộ list đã sắp xếp** chứ **không** phải list rỗng `[]`! Đây là lý do dòng 6 `(([3, 9], 0), [])` của bản C trả về `[3, 9]` và thất bại.

## 4. Giải thuật side_effect_step và lưu đồ

Các bước của `side_effect_step(func, table)`:
- **B1**: Khởi tạo `changed_rows = []`.
- **B2**: Duyệt từng dòng `idx` (từ `1`) gồm `((sales, k), _)` trong `table`:
  - Tạo bản sao `probe_sales = list(sales)`.
  - Gọi `func(probe_sales, k)` bên trong khối `try ... except Exception: pass` (bỏ qua nếu hàm ném lỗi để vẫn kiểm tra được Bẫy 5: hàm sửa rồi mới báo lỗi).
  - So sánh `probe_sales != sales`: nếu khác, thêm `idx` vào `changed_rows`.
- **B3**: Trả về `changed_rows`.

```mermaid
flowchart TD
    S([Bắt đầu side_effect_step]) --> I[changed_rows = rỗng]
    I --> L{Còn dòng idx: sales, k?}
    L -- Không --> R([Trả changed_rows])
    L -- Có --> C[probe = list sales]
    C --> F[Gọi func probe, k trong try/except]
    F --> E{probe != sales?}
    E -- Có --> A[Thêm idx vào changed_rows] --> L
    E -- Không --> L
```

## 5. Nhật ký giữ – sửa – loại bỏ

| Bản | Phần mã | Quyết định | Bằng chứng | Dòng sửa đề xuất |
|---|---|---|---|---|
| `ai_best_a` | `sales.sort(reverse=True); return sales[:k]` | **Sửa** | Tác dụng phụ: sửa dữ liệu ở dòng `4, 5, 6` (dù B2 đạt `6/6` và B3 sai `0/200`) | `return sorted(sales, reverse=True)[:k]` (hoặc `copy = sorted(sales, reverse=True); return copy[:k]`) |
| `ai_best_b` | `for _ in range(k): best = max(rest)...` | **Sửa** | B2 không đạt dòng `5` (`k=5 > len([3,9])`), B3 sai `54/200` bộ (<= 50%) | `for _ in range(min(k, len(rest))):` |
| `ai_best_c` | `return sorted(sales)[-k:]` | **Loại bỏ** | B2 sai `3/6` dòng (`4, 5, 6`), B3 sai `128/200` bộ (> 50%) | Loại bỏ hẳn do chọn sai hướng sắp xếp lẫn phép cắt âm `[-k:]` |
| `ai_best_d` | `return sorted(sales, reverse=True)[:k]` | **Giữ** | B2 `6/6` dòng đạt, B3 sai `0/200` bộ, tác dụng phụ: `không` | *(Không cần sửa)* |
