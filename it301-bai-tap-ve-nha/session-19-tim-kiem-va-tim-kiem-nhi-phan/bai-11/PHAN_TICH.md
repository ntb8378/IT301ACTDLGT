# Phân tích và thiết kế: cước theo vùng và khối lượng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `table_error` | `limits`: `list[int \| float]` các ngưỡng gam; `fees`: `list[int]` các mức cước | `None` (kể cả khi `limits == []` và `len(fees) == 1`) | Bẫy 3: thiếu/thừa cước (`len(fees) != len(limits) + 1`) → `"số mức cước phải nhiều hơn số ngưỡng một"`; ngưỡng ≤ 0 hoặc không tăng ngặt (ví dụ trùng `[500, 500]`) → `"ngưỡng phải dương và tăng dần"` |
| `quote` | `zone`: `str`; `weight`: `int \| float` (> 0); `tables`: `dict[str, tuple[list, list]]` | `int` (cước của kiện) | Bẫy 1: đúng bằng ngưỡng tính mức của ngưỡng đó; Bẫy 2: chuẩn hóa `zone` (`.strip().lower()`), vùng lạ → `"Vùng không hợp lệ: <vùng>"`; Bẫy 3: bảng lỗi → `"Bảng cước lỗi (<vùng>): <lý do>"`; Bẫy 4: `weight <= 0` → `"Khối lượng không hợp lệ: <weight>"`, không sửa `tables` |
| `quote_many` | `orders`: `list[tuple[str, str, int \| float]]` gồm `(mã, vùng, gam)`; `tables`: `dict` | `list[str]` gồm mỗi đơn `"<mã> \| <vùng> \| <gam> g \| <cước>"` và dòng cuối `"Tổng cước: <tổng>"` | Đơn lỗi in `"<mã> \| lỗi: <thông báo>"` và **không** cộng vào tổng; Bẫy 4 (`orders == []`): `["Tổng cước: 0"]`; Bẫy 5: 100.000 đơn xong trong ≤ 2 giây |

## 2. Chọn bisect_left hay bisect_right

Quy tắc "đến X g" bao gồm cả mốc X (`weight == X` vẫn thuộc mức cước tương ứng với mốc X, và chỉ từ `X + 1` mới nhảy sang mức cao hơn).
- `bisect_left(limits, weight)` trả về chỉ số đầu tiên `i` sao cho mọi phần tử bên trái đều **nhỏ hơn hẳn** `weight` (`limits[j] < weight`). Do đó khi `weight == limits[i]`, chỉ số trả về là `i`, tra đúng `fees[i]`.
- `bisect_right(limits, weight)` trả về chỉ số đầu tiên sao cho mọi phần tử bên trái đều `<= weight`, nên khi `weight == limits[i]` sẽ trả về `i + 1`, khiến kiện đúng ngưỡng bị nhảy lên mức cước trên.

Bảng đối chiếu trên vùng **liên tỉnh** (`limits = [500, 1000, 2000, 3000, 5000]`, `fees = [32000, 37000, 45000, 52000, 68000, 90000]`):

| Gam (liên tỉnh) | bisect_left | bisect_right | Cước đúng |
|---|---|---|---|
| 500 | `0` → `32000` | `1` → `37000` (sai) | `32000` |
| 501 | `1` → `37000` | `1` → `37000` | `37000` |
| 3000 | `3` → `52000` | `4` → `68000` (sai) | `52000` |
| 3001 | `4` → `68000` | `4` → `68000` | `68000` |

Vì vậy phải chọn **`bisect_left`**.

## 3. Bảng lỗi [500, 500, 2000]

Giả sử bảng cước lỗi có `limits = [500, 500, 2000]` và `fees = [22000, 27000, 33000, 45000]`:
- **Chạy tay `bisect_left([500, 500, 2000], 500)`**:
  - Ban đầu `lo = 0, hi = 3`.
  - Lượt 1: `mid = 1`, `limits[1] = 500 < 500` (Sai) → `hi = 1`.
  - Lượt 2: `mid = 0`, `limits[0] = 500 < 500` (Sai) → `hi = 0`.
  - Dừng (`lo == hi == 0`), trả về `0` → `fees[0] = 22000`.
- **Chạy tay `bisect_left([500, 500, 2000], 700)`**:
  - Ban đầu `lo = 0, hi = 3`.
  - Lượt 1: `mid = 1`, `limits[1] = 500 < 700` (Đúng) → `lo = 2`.
  - Lượt 2: `mid = 2`, `limits[2] = 2000 < 700` (Sai) → `hi = 2`.
  - Dừng (`lo == hi == 2`), trả về `2` → `fees[2] = 33000`.
- **Vì sao tra vẫn ra số mà sai ý nghĩa?** Vì `bisect_left` luôn trả về một chỉ số hợp lệ trong `[0, len(limits)]` mà không tự kiểm tra tính tăng ngặt của `limits`. Khi `500` bị lặp hai lần, khoảng `(500, 500]` là khoảng rỗng không kiện nào rơi vào được, nên `fees[1] = 27000` bị bỏ qua hoàn toàn và kiện `700 g` bị tính nhảy cóc lên `fees[2] = 33000` (đáng lẽ là mức của khoảng `(500, 2000]`).

## 4. Thiết kế quote và lưu đồ

Các bước của `quote(zone, weight, tables)` theo đúng thứ tự kiểm tra:
- **B1**: Chuẩn hóa `norm_zone = normalize(zone)`. Nếu `norm_zone not in tables` → trả `"Vùng không hợp lệ: <norm_zone>"`.
- **B2**: Kiểm tra khối lượng `weight` dương (`> 0`, không phải `bool`). Nếu sai → trả `"Khối lượng không hợp lệ: <weight>"`.
- **B3**: Lấy `(limits, fees) = tables[norm_zone]`, gọi `err = table_error(limits, fees)`. Nếu `err is not None` → trả `"Bảng cước lỗi (<norm_zone>): <err>"`.
- **B4**: Tính `idx = bisect_left(limits, weight)` và trả về `fees[idx]`.

```mermaid
flowchart TD
    S([Bắt đầu quote]) --> N[norm_zone = normalize zone]
    N --> C1{norm_zone trong tables?}
    C1 -- Không --> E1([Trả Vùng không hợp lệ])
    C1 -- Có --> C2{weight > 0 hợp lệ?}
    C2 -- Không --> E2([Trả Khối lượng không hợp lệ])
    C2 -- Có --> T[err = table_error limits, fees]
    T --> C3{err is None?}
    C3 -- Không --> E3([Trả Bảng cước lỗi])
    C3 -- Có --> B[idx = bisect_left limits, weight]
    B --> R([Trả fees idx])
```

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `quote("Nội thành", 500, TABLES)` và `quote("nội thành", 501, TABLES)` (Bẫy 1) | `22000` và `27000` | `22000` và `27000` (đạt `test_dung_nguong_moi_vung`) |
| `quote(" ngoại thành ", 3000, TABLES)` và `quote("hải đảo", 800, TABLES)` (Bẫy 2) | `42000` và `"Vùng không hợp lệ: hải đảo"` | `42000` và `"Vùng không hợp lệ: hải đảo"` |
| `quote("nội thành", 700, {"nội thành": ([500, 500, 2000], [22000, 27000, 33000, 45000])})` (Bẫy 3) | `"Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"` | `"Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"` |
| `quote("nội thành", 700, {"nội thành": ([500, 1000], [22000, 27000])})` (Bẫy 3) | `"Bảng cước lỗi (nội thành): số mức cước phải nhiều hơn số ngưỡng một"` | `"Bảng cước lỗi (nội thành): số mức cước phải nhiều hơn số ngưỡng một"` |
| `quote_many([], TABLES)` và `quote("nội thành", 0, TABLES)` (Bẫy 4) | `["Tổng cước: 0"]` và `"Khối lượng không hợp lệ: 0"` | Đạt `test_rong_va_khong_sua_bang` và kịch bản mẫu |
| 100.000 đơn ngẫu nhiên qua `quote_many` (Bẫy 5) | Xong trong ≤ 2 giây, khớp tổng cước | Đạt `test_100000_don_trong_2_giay` (5/5 test pass trong 0.35s) |

## 6. Độ phức tạp và kiểm tra bảng một lần

Gọi $m$ là số đơn trong `orders`, $v$ là số vùng trong `tables` (ở đây $v = 3$), và $k$ là số ngưỡng tối đa trong một bảng cước:
- **`table_error(limits, fees)`**: Thời gian $O(k)$ (duyệt tuyến tính kiểm tra tăng ngặt), bộ nhớ phụ $O(1)$.
- **`quote(zone, weight, tables)`**: Thời gian $O(k + \log k) = O(k)$ do gọi `table_error` tốn $O(k)$ rồi `bisect_left` tốn $O(\log k)$; bộ nhớ phụ $O(1)$.
- **`quote_many(orders, tables)`**:
  - Nếu mỗi đơn trong 100.000 đơn đều gọi lại `table_error` thì tổng thời gian là $O(m \cdot (k + \log k))$, lãng phí vì lặp lại việc kiểm tra trên cùng $v$ bảng tới $m / v$ lần. Dù với $k \approx 5$ vẫn chạy kịp, nếu $k$ lớn (hàng trăm ngưỡng) thì kiểm tra lặp trong mỗi `quote` sẽ làm chậm đáng kể.
  - **Cách kiểm tra mỗi bảng một lần (đã cài trong `quote_many`)**: Trước vòng lặp đơn, duyệt qua `tables.items()` một lần để tạo dict `table_errors = {zone: table_error(limits, fees)}` mất $O(v \cdot k)$. Trong vòng lặp $m$ đơn, chỉ tra `table_errors[norm_zone]` trong $O(1)$ rồi tra `bisect_left` trong $O(\log k)$. Tổng thời gian giảm còn $O(v \cdot k + m \log k)$, bộ nhớ phụ $O(v + m)$ (cho kết quả trả về).
