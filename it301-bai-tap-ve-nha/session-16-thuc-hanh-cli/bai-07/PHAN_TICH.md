
# Phân tích và thiết kế: lịch hẹn Vinmec

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch hẹn | Không nhập thêm | Mỗi lịch hẹn một dòng `<thứ_tự>. <HH:MM> \| <MÃ>` theo giờ tăng dần (cùng giờ thì mã nhỏ trước) | Lịch trống: `Không còn lịch hẹn`; Bẫy 1: `08:30 \| VM1001` đứng trước `08:30 \| VM1004` |
| 2. Thêm lịch hẹn | `Mã hẹn` (`str`, `VM` + 4 chữ số), `Giờ khám` (`str`, `HH:MM` trong `07:00`–`17:00`) | `Đã thêm, đứng thứ <k> trong lịch` (`k` đếm từ 1) | Bẫy 1 (chèn vào nhóm cùng giờ): trả đúng vị trí mới; Bẫy 2: cả 2 giải pháp trả cùng vị trí/lỗi; Bẫy 5: sai mã → `Lỗi: Mã hẹn phải có dạng VM và 4 chữ số`, trùng mã → `Lỗi: Mã hẹn đã có: <MÃ>`, sai giờ → `Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00` |
| 3. Gọi bệnh nhân tiếp theo | Không nhập thêm | `Mời bệnh nhân <MÃ> (hẹn <HH:MM>)` và xóa khỏi lịch | Bẫy 5 (lịch trống): `Lỗi: Không còn lịch hẹn` |
| 4. Chọn giải pháp | `1` hoặc `2` (`str`) | `Đang dùng giải pháp <1\|2>` | Bẫy 3: giữ nguyên toàn bộ lịch hiện có và tập mã đang dùng; Bẫy 5 (nhập khác `1`/`2`): `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 5. Đo so sánh hai giải pháp | Không nhập thêm (`sizes = (100, 200, 400)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Bẫy 4: giải pháp 2 thêm 5.000 lịch hẹn trong < 2 giây, không dùng `sort()`, `sorted()` |
| 6. Thoát | Không nhập thêm | `Tạm biệt!` rồi thoát vòng lặp | Menu chính chọn ngoài `1–6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo schedule = make_schedule(ScheduleV2) gồm 4 lịch hẹn mẫu (dùng Giải pháp 2).
2. Lặp vô hạn:
   a. Gọi show_menu() in 6 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. choice == "1": lấy schedule.snapshot(); nếu rỗng in "Không còn lịch hẹn", ngược lại in từng dòng "<i+1>. <giờ> | <mã>".
   d. choice == "2": đọc mã và giờ, gọi schedule.add(code, time_text); in "Đã thêm, đứng thứ <pos> trong lịch" hoặc "Lỗi: <msg>".
   e. choice == "3": gọi schedule.pop_next(); in "Mời bệnh nhân <mã> (hẹn <giờ>)" hoặc "Lỗi: <msg>".
   f. choice == "4": in menu phụ (1 hoặc 2), đọc lựa chọn, gọi switch(schedule, which); in "Đang dùng giải pháp <which>" hoặc "Lỗi: <msg>".
   g. choice == "5": gọi benchmark((100, 200, 400)) và in bảng ms.
   h. choice == "6": in "Tạm biệt!" và thoát vòng lặp.
   i. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 (`ScheduleV1`)**:
  - **Ý tưởng**: Lưu các cặp `(giờ, mã)` trong `self._items` cùng `set` `self._codes` để kiểm tra trùng mã trong $O(1)$. Mỗi lần `add`, nối cặp mới vào cuối `self._items` rồi **xếp lại toàn bộ lịch** bằng Selection sort, sau đó trả về vị trí `index + 1`.
  - **Hình lịch sau khi thêm `VM1005` lúc `07:00` vào lịch mẫu**:
    ```text
    _items = [("07:00", "VM1005"), ("07:45", "VM1002"), ("08:30", "VM1001"), ("08:30", "VM1004"), ("10:15", "VM1003")]
    (bước trung gian trước khi xếp lại: thêm ("07:00", "VM1005") vào cuối rồi Selection sort cả 5 phần tử)
    ```
  - **Mã giả `ScheduleV1.add`**:
    ```text
    kiểm tra mã, trùng mã, giờ khám -> entry = (giờ, mã)
    thêm mã vào _codes; nối entry vào cuối _items
    chạy Selection sort trên toàn bộ _items (so sánh tuple (giờ, mã))
    trả vị trí của entry trong _items + 1
    ```

- **Giải pháp 2 (`ScheduleV2`)**:
  - **Ý tưởng**: Tận dụng `self._items` luôn ở trạng thái **đã sắp xếp sẵn**. Khi `add`, dùng **tìm kiếm nhị phân (binary search)** tìm đúng vị trí `lo` trong $O(\log n)$ phép so sánh rồi `insert(lo, entry)` thẳng vào vị trí đó mà không xếp lại cả lịch; vị trí trả về là `lo + 1`.
  - **Hình lịch sau khi thêm `VM1005` lúc `07:00` vào lịch mẫu**:
    ```text
    _items = [("07:00", "VM1005"), ("07:45", "VM1002"), ("08:30", "VM1001"), ("08:30", "VM1004"), ("10:15", "VM1003")]
    (tìm kiếm nhị phân ra lo = 0 và chèn thẳng vào vị trí 0, không cần sắp xếp lại 4 phần tử còn lại)
    ```
  - **Mã giả `ScheduleV2.add`**:
    ```text
    kiểm tra mã, trùng mã, giờ khám -> entry = (giờ, mã)
    thêm mã vào _codes
    lo <- 0; hi <- len(_items)
    trong khi lo < hi:
        mid <- (lo + hi) // 2
        nếu _items[mid] < entry: lo <- mid + 1
        ngược lại: hi <- mid
    chèn entry vào _items tại chỉ số lo
    trả lo + 1
    ```

## 4. Số phép so sánh mỗi lần thêm

Gọi $n$ là số lịch hẹn hiện có trước khi thêm (sau khi thêm có $n + 1$ phần tử):
- **Giải pháp 1 (`ScheduleV1.add`)**: luôn xếp lại toàn bộ $n + 1$ phần tử bằng Selection sort nên số phép so sánh mỗi lần thêm là $\frac{(n + 1) \cdot n}{2} = \Theta(n^2)$ (nếu thêm liên tiếp $N$ lịch hẹn từ đầu thì tổng số phép so sánh là $\Theta(N^3)$).
- **Giải pháp 2 (`ScheduleV2.add`)**: dùng tìm kiếm nhị phân trên $n$ phần tử nên chỉ thực hiện $\lceil \log_2(n + 1) \rceil = O(\log n)$ phép so sánh ở mỗi lần thêm (chi phí dịch chuyển phần tử trong `list.insert` là $O(n)$ được thực thi bằng `memmove` ở mức C nên cực nhanh).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 (`ScheduleV1`) | Giải pháp 2 (`ScheduleV2`) |
|---|---|---|
| Tốc độ (`add` / nạp $N$ lịch) | $O(n^2)$ mỗi lần thêm / $O(N^3)$ nạp $N$ lịch | $O(\log n)$ so sánh + $O(n)$ chèn / $O(N^2)$ lý thuyết nhưng rất nhanh nhờ C `memmove` |
| Bộ nhớ phụ | $O(n)$ (lưu `_items` và `_codes`) | $O(n)$ (lưu `_items` và `_codes`) |
| Độ dễ đọc | Dễ hiểu (tách rõ thêm + xếp lại) | Dễ hiểu (tìm kiếm nhị phân chuẩn) |
| Dễ bảo trì | Cao | Cao, kế thừa trực tiếp `ScheduleV1` |
| Phù hợp bối cảnh | Kém (với 400 lịch đã mất ~0,87 giây; 5.000 lịch sẽ mất hàng phút) | Rất phù hợp (5.000 lịch hẹn hoàn thành trong phần nhỏ của giây, dưới 2 giây) |

Bảng số đo chức năng 5 (`benchmark((100, 200, 400))`, hạt giống `7`):

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 100 | 14.0 | 0.2 |
| 200 | 104.8 | 0.4 |
| 400 | 867.9 | 0.9 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`).

## 6. Lựa chọn

Chọn **Giải pháp 2 (`ScheduleV2`)** làm giải pháp mặc định khi khởi động chương trình vì:
- Số đo thực tế chênh lệch gần **1.000 lần** ở $n = 400$ (`867.9 ms` vs `0.9 ms`) và Giải pháp 2 đáp ứng dễ dàng ngưỡng **5.000 lịch hẹn dưới 2 giây** của bệnh viện lớn.
- Giữ nguyên bộ nhớ $O(n)$, mã nguồn gọn gàng và đảm bảo hai giải pháp trả về kết quả giống hệt nhau trên mọi chuỗi thao tác.
