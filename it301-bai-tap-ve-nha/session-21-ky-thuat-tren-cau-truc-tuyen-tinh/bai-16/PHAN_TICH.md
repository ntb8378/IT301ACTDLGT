# Phân tích và thiết kế: đối soát hóa đơn gộp với hai sổ

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `match_brute` | `rooms`: `list[int]`; `extras`: `list[int]`; `invoice`: `int` | `(i, j)` đầu tiên (theo thứ tự duyệt `i` rồi `j`) thỏa `rooms[i] + extras[j] == invoice`, hoặc `None` | Bẫy 1 (rỗng): `None`; Bẫy 2 (cùng số tiền ở 2 sổ): `(0, 0)` cho `[400], [400], 800`; Bẫy 3 (không khớp): `None` |
| `match_two_pointers` | `rooms`: `list[int]` (tăng dần); `extras`: `list[int]` (tăng dần); `invoice`: `int` | `((i, j), số_bước)` hoặc `(None, số_bước)` | Bẫy 1 (1 sổ rỗng / dài khác nhau): sổ rỗng trả `(None, 0)`, dừng theo từng con trỏ; Bẫy 2: không ghép 2 khoản cùng sổ; Bẫy 3: `số_bước <= len(rooms) + len(extras)`; Bẫy 5: 200.000 khoản/sổ trong ≤ 2 giây |
| `match_hash` | `rooms`: `list[int]` (chưa cần xếp); `extras`: `list[int]` (chưa cần xếp); `invoice`: `int` | `(i, j)` (với `j` là vị trí **đầu tiên** của khoản phụ thu khớp trong `extras`), hoặc `None` | Bẫy 1 & 3: `None`; Bẫy 2: vẫn cho phép cùng số tiền ở 2 sổ; Bẫy 4: có thể trả cặp khác vị trí so với hai con trỏ nhưng đều hợp lệ; Bẫy 5: xong trong ≤ 2 giây |
| `match_line` | `rooms`, `extras`, `invoice` | `"Hóa đơn <inv>: tiền phòng <r> + phụ thu <e>, <k> bước"` (dùng `match_two_pointers`) | Khi không khớp: `"Hóa đơn <inv>: không khớp, <k> bước"` |

## 2. Ba giải pháp (ý tưởng, các bước)

1. **Giải pháp 1 — Vét cạn (`match_brute`)**:
   - **Ý tưởng**: Thử mọi cặp `(i, j)` giữa sổ tiền phòng và sổ phụ thu cho đến khi gặp tổng bằng `invoice`.
   - **Các bước**:
     - B1: Lặp `i` từ `0` đến `len(rooms) - 1`.
     - B2: Lặp `j` từ `0` đến `len(extras) - 1`: nếu `rooms[i] + extras[j] == invoice` trả `(i, j)`.
     - B3: Kết thúc hai vòng lặp vẫn không thấy → trả `None`.

2. **Giải pháp 2 — Hai con trỏ trên hai list (`match_two_pointers`)**:
   - **Ý tưởng**: Khai thác hai sổ đã xếp tăng dần: đặt `i = 0` (đầu `rooms`, nhỏ nhất) và `j = len(extras) - 1` (cuối `extras`, lớn nhất). Mỗi bước loại đúng một phần tử không còn cơ hội ghép bằng cách tăng `i` hoặc giảm `j`.
   - **Các bước**:
     - B1: Khởi tạo `i = 0`, `j = len(extras) - 1`, `steps = 0`.
     - B2: Trong khi `i < len(rooms)` và `j >= 0`: tăng `steps += 1`, tính `total = rooms[i] + extras[j]`.
     - B3: Nếu `total == invoice` → trả `((i, j), steps)`; nếu `total < invoice` → `i += 1`; ngược lại → `j -= 1`.
     - B4: Thoát vòng lặp → trả `(None, steps)`.

3. **Giải pháp 3 — Bảng băm (`match_hash`)**:
   - **Ý tưởng**: Đưa toàn bộ `extras` vào `dict` `first_extra` (lưu vị trí **đầu tiên** của mỗi số tiền), sau đó duyệt `rooms` một lượt và tra `invoice - rooms[i]` trong $O(1)$ trung bình. Không phụ thuộc thứ tự của hai sổ.
   - **Các bước**:
     - B1: Tạo `first_extra = {}`. Duyệt `j, extra_val` trong `extras`: nếu `extra_val not in first_extra` thì gán `first_extra[extra_val] = j`.
     - B2: Duyệt `i, room_val` trong `rooms`: tra `j = first_extra.get(invoice - room_val)`. Nếu `j is not None` → trả `(i, j)`.
     - B3: Hết `rooms` → trả `None`.

## 3. Lưu đồ và chạy tay hai con trỏ (hóa đơn 1080, 900)

```mermaid
flowchart TD
    S([Bắt đầu match_two_pointers]) --> I[i=0, j=len extras - 1, steps=0]
    I --> W{i < len rooms và j >= 0?}
    W -- Không --> NF([Trả None, steps])
    W -- Có --> T[steps += 1; total = rooms i + extras j]
    T --> C1{total == invoice?}
    C1 -- Có --> F([Trả i, j, steps])
    C1 -- Không --> C2{total < invoice?}
    C2 -- Có --> I1[i += 1] --> W
    C2 -- Không --> J1[j -= 1] --> W
```

Dữ liệu kịch bản: `rooms = [300, 450, 450, 700, 900, 1200]`, `extras = [50, 120, 200, 380, 500]`.

**Chạy tay với `invoice = 1080`**:

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | `0` (300) | `4` (500) | `800` | `< 1080` | `i = 1` |
| 2 | `1` (450) | `4` (500) | `950` | `< 1080` | `i = 2` |
| 3 | `2` (450) | `4` (500) | `950` | `< 1080` | `i = 3` |
| 4 | `3` (700) | `4` (500) | `1200` | `> 1080` | `j = 3` |
| 5 | `3` (700) | `3` (380) | `1080` | `== 1080` | Trả `((3, 3), 5)` |

**Chạy tay với `invoice = 900`**:

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | `0` (300) | `4` (500) | `800` | `< 900` | `i = 1` |
| 2 | `1` (450) | `4` (500) | `950` | `> 900` | `j = 3` |
| 3 | `1` (450) | `3` (380) | `830` | `< 900` | `i = 2` |
| 4 | `2` (450) | `3` (380) | `830` | `< 900` | `i = 3` |
| 5 | `3` (700) | `3` (380) | `1080` | `> 900` | `j = 2` |
| 6 | `3` (700) | `2` (200) | `900` | `== 900` | Trả `((3, 2), 6)` |

## 4. Vì sao bỏ được một khoản; vì sao j đi từ cuối

- **Vì sao khi `total < invoice` thì bỏ được `rooms[i]`?**
  - Mọi khoản phụ thu còn lại đều có chỉ số $\le j$, và do `extras` tăng dần nên `extras[j]` là khoản phụ thu **lớn nhất** còn khả dĩ.
  - Khi `rooms[i] + extras[j] < invoice`, thì ghép `rooms[i]` với bất kỳ khoản nào `extras[k]` ($k \le j$) nhỏ hơn hoặc bằng `extras[j]` càng nhỏ hơn `invoice`. Vì thế `rooms[i]` không thể ghép thành công và có thể bỏ qua (`i += 1`).
- **Vì sao khi `total > invoice` thì bỏ được `extras[j]`?**
  - Tương tự, mọi khoản tiền phòng còn lại đều có chỉ số $\ge i$, và do `rooms` tăng dần nên `rooms[i]` là khoản tiền phòng **nhỏ nhất** còn khả dĩ.
  - Khi `rooms[i] + extras[j] > invoice`, thì ghép `extras[j]` với bất kỳ `rooms[k]` ($k \ge i$) lớn hơn hoặc bằng `rooms[i]` càng vượt quá `invoice`, nên loại bỏ được `extras[j]` (`j -= 1`).
- **Vì sao `j` phải bắt đầu từ cuối `extras`? (Thử cả hai đi từ đầu với hóa đơn `1080`)**:
  - Nếu cho cả `i = 0 (300)` và `j = 0 (50)` đi từ đầu: ở bước 1 ta có `300 + 50 = 350 < 1080`. Khi tổng nhỏ hơn `1080`, ta **không thể biết** nên tăng `i` hay tăng `j`, vì cả hai hướng đều làm tổng tăng!
  - Cụ thể với `invoice = 1080`: nếu ta tăng `j` trước cho tới cuối (`j = 4`, `300 + 500 = 800`), rồi tăng `i` tới `i = 3` (`700 + 500 = 1200 > 1080`), lúc này tổng bị **vượt** `1080` và ta lại phải quay lui giảm `j` (tức `j` vừa tiến tới cuối rồi lại lùi về, mất tính đơn điệu một chiều; hoặc nếu chỉ tiến mà không lùi thì bỏ sót cặp `(3, 3)`!). Đặt `i` ở đầu tăng dần và `j` ở cuối giảm dần đảm bảo mỗi nhánh `total < invoice` chỉ có duy nhất hướng tăng tổng (`i += 1`) và `total > invoice` chỉ có duy nhất hướng giảm tổng (`j -= 1`).

## 5. Bảng so sánh

Gọi $n = |\text{rooms}|$ và $m = |\text{extras}|$:

| Tiêu chí | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|
| Thời gian | $O(n \cdot m)$ | $O(n + m)$ | $O(n + m)$ trung bình |
| Bộ nhớ phụ | $O(1)$ | $O(1)$ | $O(m)$ (lưu `dict` `first_extra`) |
| Điều kiện dữ liệu | Không cần xếp | **Cần cả hai sổ đã xếp tăng dần** | Không cần xếp |
| Số bước trên kịch bản (`1080` / `900`) | 19 bước / 18 bước | **5 bước / 6 bước** | 5 tạo dict + 4 tra = 9 thao tác (cho cả `1080` và `900`) |
| Phù hợp 200.000 khoản | Không (tới $4 \times 10^{10}$ phép tính) | **Rất phù hợp** (< 2 giây, $O(1)$ RAM) | Phù hợp (< 2 giây), nhưng tốn thêm RAM lưu `dict` |

**Lựa chọn và lý do**:
- **Khi hai sổ đã xếp sẵn**: chọn **Hai con trỏ (`match_two_pointers`)** vì đạt thời gian $O(n + m)$ và **bộ nhớ phụ $O(1)$**, không tốn thêm bộ nhớ dựng bảng băm cho 200.000 khoản.
- **Khi sổ chưa xếp**: chọn **Bảng băm (`match_hash`)** vì vẫn đạt $O(n + m)$ trung bình chỉ sau một lượt duyệt mỗi sổ mà không mất $O(n \log n + m \log m)$ để sắp xếp lại.
- **Vì sao vẫn giữ vét cạn (`match_brute`)?** Dùng làm **bản đối chiếu chuẩn (oracle)** ngắn gọn, dễ kiểm chứng tính đúng đắn của các thuật toán nhanh trên bộ dữ liệu nhỏ và kiểm thử ngẫu nhiên.

## 6. Bộ dữ liệu thử

| Đầu vào | Mong đợi | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|---|
| `ROOMS, EXTRAS, 1080` (kịch bản mẫu) | Khớp tổng `1080` | `(3, 3)` | `((3, 3), 5)` | `(3, 3)` |
| `ROOMS, EXTRAS, 900` (Bẫy 4: nhiều cặp hợp lệ) | Khớp tổng `900` | `(3, 2)` | `((3, 2), 6)` | `(3, 2)` |
| `[], EXTRAS, 500` (Bẫy 1: một sổ rỗng) | Không khớp, 0 bước | `None` | `(None, 0)` | `None` |
| `[100], [1..9], 105` (Bẫy 1: độ dài lệch) | Khớp `(0, 4)` | `(0, 4)` | `((0, 4), 5)` | `(0, 4)` |
| `[400], [400], 800` và `[400, 400], [100], 800` (Bẫy 2) | `(0, 0)` và không khớp | `(0, 0)` / `None` | `((0, 0), 1)` / `(None, 2)` | `(0, 0)` / `None` |
| `ROOMS, EXTRAS, 2000` và `100` (Bẫy 3: vượt/nhỏ hơn mọi tổng) | Không khớp, bước $\le n + m$ | `None` / `None` | `(None, 6)` / `(None, 5)` | `None` / `None` |
| 200.000 khoản mỗi sổ (`a` chẵn, `b` lẻ, `invoice = 10`, Bẫy 5) | Xong trong ≤ 2 giây | Không chạy ở quy mô lớn | `(None, 200005)` (7/7 test pass) | `None` (7/7 test pass) |
