# Phân tích và thiết kế: ghép hai phòng vừa đúng ngân sách cho đoàn

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `sort_rooms` | `rooms`: `list[tuple[str, int]]` các cặp `(mã phòng, giá)` | `list` mới xếp tăng dần theo `(giá, mã phòng)` | Bẫy 2: không làm đổi thứ tự `rooms` gốc; `rooms` rỗng trả `[]` |
| `find_pair` | `sorted_rooms`: `list[tuple[str, int]]` đã xếp tăng dần theo giá; `budget`: `int` | `((lo, hi), số_bước)` với `lo < hi` và tổng giá bằng `budget` | Bẫy 1 (chưa xếp): có thể trả `(None, ...)` dù có cặp; Bẫy 3 (1 phòng / 2 phòng cùng giá): 1 phòng trả `(None, 0)`, 2 phòng cùng giá trả `((0, 1), 1)`; Bẫy 4 (không khớp / rỗng): `(None, số_bước)` với tối đa `max(0, n - 1)` bước |
| `pair_rooms` | `rooms`: `list[tuple[str, int]]`; `budget`: `int` | `"Ngân sách <b >: <mã_rẻ> (<giá>) + <mã_đắt> (<giá>), <k> bước"` | Bẫy 2: không sửa `rooms`; Bẫy 3 & 4: `"Ngân sách <b >: không ghép được, <k> bước"` (rỗng hoặc 1 phòng có `0 bước`) |
| `pair_many` | `rooms`: `list[tuple[str, int]]`; `budgets`: `list[int]` | `list[str]` tương ứng từng ngân sách theo đúng thứ tự nhập | Bẫy 5: gọi `sort_rooms` đúng **1 lần**, 20.000 phòng và 100 ngân sách xong trong ≤ 2 giây |

## 2. Giải thuật find_pair và lưu đồ

Các bước của `find_pair(sorted_rooms, budget)`:
- **B1**: Khởi tạo hai con trỏ `lo = 0`, `hi = len(sorted_rooms) - 1`, và `steps = 0`.
- **B2**: Trong khi `lo < hi` (đảm bảo hai phòng luôn khác nhau):
  - Tăng `steps += 1` và tính `total = sorted_rooms[lo][1] + sorted_rooms[hi][1]`.
  - Nếu `total == budget`: trả ngay `((lo, hi), steps)`.
  - Nếu `total < budget`: dịch con trỏ trái `lo += 1`.
  - Ngược lại (`total > budget`): dịch con trỏ phải `hi -= 1`.
- **B3**: Khi `lo >= hi` (hết cặp khả dĩ), trả `(None, steps)`.

```mermaid
flowchart TD
    S([Bắt đầu find_pair]) --> I[lo=0, hi=n-1, steps=0]
    I --> W{lo < hi?}
    W -- Không --> NF([Trả None, steps])
    W -- Có --> T[steps += 1; total = giá lo + giá hi]
    T --> C1{total == budget?}
    C1 -- Có --> F([Trả lo, hi, steps])
    C1 -- Không --> C2{total < budget?}
    C2 -- Có --> L[lo += 1] --> W
    C2 -- Không --> H[hi -= 1] --> W
```

## 3. Chạy tay ngân sách 1310

Danh sách sau `sort_rooms(ROOMS)`:
`0: (P102, 450), 1: (P305, 520), 2: (P204, 610), 3: (P101, 700), 4: (P407, 780), 5: (P306, 890), 6: (P203, 950)`.

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | `0` (`P102`, 450) | `6` (`P203`, 950) | `1400` | `> 1310` | `hi = 5` |
| 2 | `0` (`P102`, 450) | `5` (`P306`, 890) | `1340` | `> 1310` | `hi = 4` |
| 3 | `0` (`P102`, 450) | `4` (`P407`, 780) | `1230` | `< 1310` | `lo = 1` |
| 4 | `1` (`P305`, 520) | `4` (`P407`, 780) | `1300` | `< 1310` | `lo = 2` |
| 5 | `2` (`P204`, 610) | `4` (`P407`, 780) | `1390` | `> 1310` | `hi = 3` |
| 6 | `2` (`P204`, 610) | `3` (`P101`, 700) | `1310` | `== 1310` | Trả `((2, 3), 6)` |

Kết quả: `"Ngân sách 1310: P204 (610) + P101 (700), 6 bước"`.

## 4. Vì sao bỏ được một đầu; ví dụ chưa xếp cho kết quả sai

- **Vì sao khi `total > budget` thì bỏ được phòng đắt nhất còn lại (`hi`)?**
  - Mọi phòng còn khả dĩ ghép với `hi` đều có chỉ số $k \in [lo, hi - 1]$.
  - Vì danh sách **đã xếp tăng dần theo giá**, phòng `lo` chính là phòng có giá **nhỏ nhất** trong tất cả các phòng còn lại (`sorted_rooms[k][1] >= sorted_rooms[lo][1]`).
  - Khi ghép `hi` với phòng rẻ nhất `lo` mà tổng đã lớn hơn `budget`, thì ghép `hi` với bất kỳ phòng `k` đắt hơn (hoặc bằng) `lo` nào cũng chắc chắn có tổng $\ge \text{total} > \text{budget}$. Do đó `hi` không thể nằm trong bất kỳ cặp hợp lệ nào nữa và có thể loại bỏ an toàn (`hi -= 1`).
- **Câu nào trong lập luận cần dữ liệu đã xếp?**
  - Chính nhận định: *"phòng ở con trỏ `lo` là phòng rẻ nhất trong mọi phòng còn lại từ `lo` đến `hi - 1` (và tương tự `hi` là phòng đắt nhất)"* chỉ đúng khi mảng đã được sắp xếp tăng dần theo giá.
- **Ví dụ 3 phòng chưa xếp cho kết quả sai**:
  - Xét `rooms = [("A", 700), ("B", 400), ("C", 600)]` (chưa xếp), `budget = 1000` (cặp đúng là `B + C = 400 + 600 = 1000`):
    - Bước 1: `lo = 0 (700), hi = 2 (600)` → tổng `1300 > 1000` → bỏ nhầm `C (600)` (`hi = 1`).
    - Bước 2: `lo = 0 (700), hi = 1 (400)` → tổng `1100 > 1000` → `hi = 0`, dừng và trả `None` (bỏ sót cặp `B + C`)!

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `find_pair([("A", 700), ("B", 400), ("C", 600)], 1000)` (Bẫy 1: chưa xếp) | Sai (`None`) nếu gọi thẳng; qua `pair_rooms` cho `B (400) + C (600), 1 bước` | `pair_rooms` trả `"Ngân sách 1000: B (400) + C (600), 1 bước"` |
| `pair_many(ROOMS, [1310, 1400])` rồi kiểm tra `ROOMS[0], ROOMS[-1]` (Bẫy 2) | `ROOMS` giữ nguyên `("P101", 700)` ở đầu, `("P407", 780)` ở cuối | Đạt trong `test_xep_khong_doi_list_goc` |
| `pair_rooms([("P501", 700)], 1400)` và `pair_rooms([("P502", 700), ("P501", 700)], 1400)` (Bẫy 3) | `"Ngân sách 1400: không ghép được, 0 bước"` và `"Ngân sách 1400: P501 (700) + P502 (700), 1 bước"` | Đúng từng chữ trong `test_rong_mot_phong_va_cung_gia` |
| `pair_rooms([], 1400)` và `pair_rooms(ROOMS, 1040)` (Bẫy 4) | `"Ngân sách 1400: không ghép được, 0 bước"` và `"Ngân sách 1040: không ghép được, 6 bước"` | Đúng từng chữ |
| 300 bộ ngẫu nhiên đối chiếu với vét cạn (Bẫy 4) | Mọi bộ đều có hoặc không khớp với vét cạn, `steps <= max(0, n - 1)` | Đạt `test_doi_chieu_vet_can_tren_300_bo_nho` |
| `pair_many` với 20.000 phòng và 100 ngân sách (Bẫy 5) | Xong trong ≤ 2 giây, chỉ gọi `sort_rooms` đúng 1 lần | Đạt cả 2 test (toàn bộ 6/6 test pass trong 0.47s) |

## 6. Độ phức tạp

Gọi $n$ là số phòng và $q$ là số ngân sách yêu cầu:
- **`pair_many(rooms, budgets)` (cách đã cài: xếp 1 lần + hai con trỏ)**:
  - Thời gian: $O(n \log n + q \cdot n)$ — tốn $O(n \log n)$ để chạy `sort_rooms` **đúng 1 lần**, sau đó mỗi trong $q$ ngân sách chỉ tốn tối đa $n - 1$ bước ($O(n)$).
  - Bộ nhớ phụ: $O(n + q)$ — $O(n)$ cho bản sao đã xếp `ordered` (dùng chung cho mọi ngân sách, không cần `dict`/`set` mới ở từng yêu cầu) và $O(q)$ cho danh sách kết quả trả về.
- **So với xếp lại trong từng yêu cầu**: tốn $O(q \cdot n \log n)$ thời gian (khi $n = 20.000, q = 100$, phải sắp xếp lại 100 lần thay vì 1 lần, chậm hơn nhiều).
- **So với vét cạn hai vòng lặp**: tốn $O(q \cdot n^2)$ thời gian ($100 \times 20.000^2 / 2 = 2 \times 10^{10}$ phép toán, không thể xong trong vài giây) dù bộ nhớ phụ chỉ là $O(q)$.
