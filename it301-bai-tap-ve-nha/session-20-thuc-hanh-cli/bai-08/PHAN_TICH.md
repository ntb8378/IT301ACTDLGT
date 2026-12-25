# Phân tích và thiết kế: tốc độ bốc dỡ Gemadept

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ cập bến | Không nhập thêm | Mỗi tàu một dòng `<mã> \| <số container> container` theo thứ tự hàng chờ | Chưa có tàu nào: không in dòng nào |
| 2. Thêm tàu | `Mã tàu` (`GMD` + 2 chữ số), `Số container` (`int` trong `1..5000`) | `Đã thêm <mã>` (thêm vào cuối hàng chờ) | Trùng mã → `Lỗi: Mã tàu đã có: <mã>`; sai mã → `Lỗi: Mã tàu phải có dạng GMD và 2 chữ số`; sai số container (`0`, `5001`, âm, chữ) → `Lỗi: Số container phải là số nguyên từ 1 đến 5000` |
| 3. Chọn giải pháp | `1` hoặc `2` (`str`) | `Đang dùng giải pháp <1\|2>` | Sai lựa chọn → `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 4. Tìm tốc độ nhỏ nhất | `Số giờ cho phép` (`int` trong `1..10000`) | Số giờ từng tàu `<mã> \| <c> container \| <h> giờ`, `Tốc độ nhỏ nhất: <s> container/giờ, tổng <h>/<T> giờ`, `Giải pháp <g>: <k> lần kiểm tra` | Bẫy 1: `s` kịp còn `s - 1` không kịp; Bẫy 2 (`T == n`): `s = max(container)`; Bẫy 3 (`T < n` hoặc kho rỗng): `Lỗi: Không thể xong <n> tàu trong <T> giờ`, `Lỗi: Chưa có tàu nào`; sai `T`: `Lỗi: Số giờ phải là số nguyên từ 1 đến 10000` |
| 5. Đo so sánh hai giải pháp | Không nhập thêm (`sizes = (100, 200, 400)`, `hours = 3n`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms) \| kiểm tra 1 \| kiểm tra 2` | Bẫy 4: 2 giải pháp cùng kết quả trên 300 bộ ngẫu nhiên; Bẫy 5: Giải pháp 2 với 100.000 tàu trong ≤ 3 giây, ≤ 13 lần kiểm tra |
| 6. Thoát | Không nhập thêm | `Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo ships = make_ships() (5 tàu mẫu), which = "2", find = choose("2").
2. Lặp vô hạn:
   a. Gọi show_menu() in 6 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. choice == "1": in từng tàu "<mã> | <c> container".
   d. choice == "2": đọc mã tàu, số container; gọi add_ship(...) -> "Đã thêm <mã>" hoặc "Lỗi: <msg>".
   e. choice == "3": in menu phụ (1, 2), đọc lựa chọn, gọi choose(w) -> cập nhật find, which và in "Đang dùng giải pháp <which>", hoặc "Lỗi: <msg>".
   f. choice == "4": đọc số giờ, gọi check_hours rồi find(ships, hours) -> in từng tàu, dòng tốc độ nhỏ nhất và số lần kiểm tra, hoặc "Lỗi: <msg>".
   g. choice == "5": gọi benchmark() và in bảng ms + số lần kiểm tra.
   h. choice == "6": in "Tạm biệt!" và thoát.
   i. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả

**Bảng `hours_needed(ships, speed)` trên dữ liệu mẫu** (`[340, 125, 610, 90, 455]`):

| Tốc độ `s` | Số giờ từng tàu | `hours_needed(ships, s)` | Kịp trong 20 giờ? |
|---|---|---|---|
| `50` | `7 + 3 + 13 + 2 + 10` | `35` | Không |
| `89` | `4 + 2 + 7 + 2 + 6` | `21` | Không |
| `90` | `4 + 2 + 7 + 1 + 6` | `20` | **Có (nhỏ nhất)** |
| `200` | `2 + 1 + 4 + 1 + 3` | `11` | Có |
| `610` | `1 + 1 + 1 + 1 + 1` | `5` | Có |

Khi tốc độ `s` tăng, `ceil(c / s)` không bao giờ tăng nên `hours_needed(ships, s)` là hàm **giảm đơn điệu (monotonic non-increasing)**. Nhờ tính chất này, miền tốc độ `[1, max_c]` chia thành hai nửa liên tiếp: nửa trái đều không kịp (`> hours`), nửa phải đều kịp (`<= hours`), nên tìm được ranh giới bằng tìm kiếm nhị phân.

**Vì sao đoạn tìm là `[1, tàu lớn nhất]` (`[1, max_c]`)?**
- Tốc độ nguyên dương nhỏ nhất có thể là `1` container/giờ.
- Ở tốc độ `s = max_c` (số container của tàu lớn nhất), mọi tàu đều có `c <= max_c` nên chỉ cần đúng `ceil(c / max_c) = 1` giờ; tổng số giờ bằng đúng `n` tàu. Vì `check_feasible` đã bảo đảm `hours >= n`, tốc độ `max_c` **luôn kịp**, và tăng tốc độ lớn hơn `max_c` không thể làm số giờ giảm dưới `n` nữa.

**Giải pháp 1 (`min_speed_v1`)**:
- Ý tưởng: Thử lần lượt `speed = 1, 2, 3, ...` cho đến lần đầu tiên `hours_needed(ships, speed) <= hours`.
- Mã giả:
  ```text
  check_feasible(ships, hours)
  speed <- 1; checks <- 0
  lặp vô hạn:
      checks <- checks + 1
      nếu hours_needed(ships, speed) <= hours: trả (speed, checks)
      speed <- speed + 1
  ```

**Giải pháp 2 (`min_speed_v2`)**:
- Ý tưởng: Tìm kiếm nhị phân tốc độ nhỏ nhất trên `[1, max_c]` thay vì tăng từng bước 1.
- Mã giả:
  ```text
  check_feasible(ships, hours)
  lo <- 1; hi <- max(container); best <- hi; checks <- 0
  trong khi lo <= hi:
      mid <- (lo + hi) // 2
      checks <- checks + 1
      nếu hours_needed(ships, mid) <= hours:
          best <- mid; hi <- mid - 1
      ngược lại:
          lo <- mid + 1
  trả (best, checks)
  ```

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ

- **Các bước giải thuật Giải pháp 2**:
  - **B1**: Gọi `check_feasible(ships, hours)` để loại trường hợp rỗng hoặc `hours < len(ships)`.
  - **B2**: Khởi tạo `lo = 1`, `hi = max_c`, `best = hi`, `checks = 0`.
  - **B3**: Trong khi `lo <= hi`, chọn `mid = (lo + hi) // 2`, tăng `checks += 1` và tính `hours_needed(ships, mid)`.
  - **B4**: Nếu `<= hours` (kịp): ghi nhận `best = mid` và thu hẹp về trái `hi = mid - 1` để tìm tốc độ nhỏ hơn; ngược lại đẩy `lo = mid + 1`.
  - **B5**: Khi `lo > hi`, trả về `(best, checks)`.
- **Câu bất biến của `best`**: Tại mọi thời điểm trước và sau mỗi vòng lặp, `best` luôn là **tốc độ hợp lệ nhỏ nhất đã kiểm tra được mà kịp trong `<= hours` giờ**, và mọi tốc độ nhỏ hơn `best` có khả năng tốt hơn đều nằm trọn trong đoạn `[lo, hi]`.

**Chạy tay trên dữ liệu mẫu (`max_c = 610`) với `hours = 20`** (`lo = 1, hi = 610, best = 610`):

| Lần | `lo` | `hi` | `mid` | `hours_needed(ships, mid)` | So với `20` | Cập nhật |
|---|---|---|---|---|---|---|
| 1 | 1 | 610 | 305 | `8` | `<= 20` | `best = 305, hi = 304` |
| 2 | 1 | 304 | 152 | `13` | `<= 20` | `best = 152, hi = 151` |
| 3 | 1 | 151 | 76 | `24` | `> 20` | `lo = 77` |
| 4 | 77 | 151 | 114 | `16` | `<= 20` | `best = 114, hi = 113` |
| 5 | 77 | 113 | 95 | `19` | `<= 20` | `best = 95, hi = 94` |
| 6 | 77 | 94 | 85 | `22` | `> 20` | `lo = 86` |
| 7 | 86 | 94 | 90 | `20` | `<= 20` | `best = 90, hi = 89` |
| 8 | 86 | 89 | 87 | `22` | `> 20` | `lo = 88` |
| 9 | 88 | 89 | 88 | `21` | `> 20` | `lo = 89` |
| 10 | 89 | 89 | 89 | `21` | `> 20` | `lo = 90` |

Kết thúc vòng lặp (`lo = 90 > hi = 89`), trả về `(90, 10)` (tốc độ `90`, `10` lần kiểm tra).

## 5. So sánh 5 tiêu chí và số đo

Gọi $n$ là số tàu và $M = \max(\text{container}) \le 5.000$:

| Tiêu chí | Giải pháp 1 (`min_speed_v1`) | Giải pháp 2 (`min_speed_v2`) |
|---|---|---|
| Thời gian (Big-O) | $O(s^* \cdot n)$ với $s^* \le M$ (tới $O(M \cdot n)$) | $O(n \log M)$ (chỉ tối đa $\lceil \log_2 M \rceil \le 13$ lần duyệt $n$ tàu) |
| Bộ nhớ phụ | $O(1)$ | $O(1)$ |
| Độ dễ đọc | Rất dễ đọc | Dễ đọc (tìm nhị phân trên đáp án) |
| Dễ bảo trì | Cao | Cao, có bất biến `best` rõ ràng |
| Phù hợp bối cảnh | Chậm khi `s*` lớn (tới hàng nghìn lần quét hàng chờ) | Rất phù hợp cảng cao điểm (100.000 tàu chỉ cần ≤ 13 lần kiểm tra, xong trong < 3 giây) |

Bảng số đo chức năng 5 (`sizes = (100, 200, 400)`, `hours = 3n`, hạt giống `20`):

| n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2 |
|---|---|---|---|---|
| 100 | 11.1 | 0.1 | 894 | 13 |
| 200 | 16.8 | 0.3 | 876 | 13 |
| 400 | 37.4 | 0.5 | 941 | 12 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`).

## 6. Lựa chọn

Chọn **Giải pháp 2 (`min_speed_v2`)** cho cảng Gemadept vì:
- Số lần kiểm tra `hours_needed` luôn bị chặn trên bởi $\lfloor \log_2 5000 \rfloor + 1 = 13$ dù có $n = 100.000$ tàu hay tốc độ tối ưu là mấy nghìn container/giờ, nhanh hơn Giải pháp 1 hàng chục đến hàng trăm lần (`0.5 ms` vs `37.4 ms` ở $n = 400$, `12` vs `941` lần kiểm tra).
- Độ phức tạp bộ nhớ vẫn giữ $O(1)$ và kết quả khớp tuyệt đối với Giải pháp 1 trên 300 bộ kiểm tra ngẫu nhiên.
