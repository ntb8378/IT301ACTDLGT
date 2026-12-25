# Phân tích và thiết kế: vé khứ hồi Bamboo Airways

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem chuyến bay | Không nhập thêm | Hai mục `Chiều đi:` và `Chiều về:`, mỗi chuyến `<mã> \| <giá>đ` | Luôn giữ đúng thứ tự gốc của `make_flights()` |
| 2. Chọn giải pháp | `1` hoặc `2` (`str`) | `Đang dùng giải pháp <1\|2>` | Nhập ngoài `1`/`2`: `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 3. Tìm cặp vé cho một ngân sách | `Ngân sách` (`str`, số nguyên `1..100000000`, cho phép dấu `.` ngăn cách) | `<ngân sách>đ: <mã đi> + <mã về> = <tổng>đ`, hoặc `<ngân sách>đ: không có cặp vé nào` | Bẫy 1 (`3.000.000`): `QH203 + QH202 = 2.980.000đ`; Bẫy 2 (`1.880.000` vs `1.879.999`): ghép được `QH205 + QH204` vs `không có cặp vé nào`; Bẫy 3 (ngân sách nhỏ/chiều rỗng): `không có cặp vé nào`; sai ngân sách → `Lỗi: Ngân sách phải là số nguyên từ 1 đến 100000000` |
| 4. Tìm cho nhiều ngân sách | Chuỗi ngân sách cách nhau bởi `;` (bỏ phần rỗng) | Mỗi ngân sách một dòng kết quả như chức năng 3 | Bẫy 4: 2 giải pháp khớp nhau trên 300 bộ ngẫu nhiên; sai ở vị trí `k` → `Lỗi: Ngân sách thứ <k>: <lỗi>`; chỉ dấu `;`/trống → `Lỗi: Chưa nhập ngân sách nào` |
| 5. Đo so sánh hai giải pháp | Không nhập thêm (`sizes = (300, 600, 1200)`, ngân sách `4.000.000`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Bẫy 5: Giải pháp 2 với 20.000 chuyến mỗi chiều xong trong ≤ 2 giây, không sửa list gốc |
| 6. Thoát | Không nhập thêm | `Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo outs, rets = make_flights(), find = choose("2") (mặc định Giải pháp 2).
2. Lặp vô hạn:
   a. Gọi show_menu() in 6 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. choice == "1": in danh sách Chiều đi và Chiều về.
   d. choice == "2": in menu phụ (1, 2), đọc lựa chọn, gọi choose(which); cập nhật find hoặc in "Lỗi: ...".
   e. choice == "3": đọc ngân sách, gọi check_budget rồi find(outs, rets, budget) -> show_pair(...) hoặc "Lỗi: ...".
   f. choice == "4": đọc chuỗi ngân sách, gọi many_budgets(find, outs, rets, text) -> show_pair từng dòng hoặc "Lỗi: ...".
   g. choice == "5": gọi benchmark() và in bảng ms.
   h. choice == "6": in "Tạm biệt!" và thoát.
   i. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 (`best_pair_v1` — thử mọi cặp)**:
  - **Ý tưởng**: Duyệt hai vòng lặp lồng nhau qua từng chuyến đi và từng chuyến về. Nếu `out_price + ret_price <= budget` và cặp đó tốt hơn `best` hiện tại (theo `better`), cập nhật `best`.
  - **Hình trên dữ liệu mẫu với ngân sách `3.000.000`** (5×5 = 25 cặp, có 4 cặp cùng tổng lớn nhất `2.980.000`):
    - `QH201 (1.290k) + QH206 (1.790k) = 3.080k` (vượt) → tốt nhất với `QH201` là `QH202 (1.390k)` = `2.680k`.
    - `QH203 (1.590k) + QH202 (1.390k) = 2.980k`; `QH203 + QH208 = 2.980k`; `QH209 + QH202 = 2.980k`; `QH209 + QH208 = 2.980k`.
    - Hàm `better` chọn `("QH203", "QH202", 2980000)`.
  - **Mã giả**:
    ```text
    best <- None
    với mỗi (out_code, out_price) trong outs:
        với mỗi (ret_code, ret_price) trong rets:
            nếu out_price + ret_price <= budget:
                cập nhật best theo better((out_code, ret_code, tổng), best)
    trả best
    ```

- **Giải pháp 2 (`best_pair_v2` — xếp một chiều + tìm nhị phân)**:
  - **Ý tưởng**: Tạo bản sao `sorted_rets` xếp theo `(giá tăng dần, mã tăng dần)` (giữ nguyên `outs`, `rets`). Với mỗi chuyến đi `out_price`, phần ngân sách còn lại là `remain = budget - out_price`. Dùng `bisect_right` tìm chuyến về có giá lớn nhất `<= remain`, rồi dùng `bisect_left` lấy chuyến về có mã nhỏ nhất trong nhóm cùng giá đó.
  - **Vì sao chỉ cần xếp một chiều và với mỗi chuyến đi chỉ cần một chuyến về?**
    1. Ta duyệt từng chuyến đi ở vòng ngoài nên không cần `outs` có thứ tự. Chỉ cần tìm nhanh trong `rets` nên chỉ xếp `rets`.
    2. Với một chuyến đi cố định, tổng `out_price + ret_price` lớn nhất `<= budget` tương ứng duy nhất với `ret_price` lớn nhất `<= budget - out_price`; trong số các chuyến về cùng mức giá lớn nhất đó, chỉ có chuyến có `ret_code` nhỏ nhất mới có cơ hội thắng theo `better`. Do đó mỗi chuyến đi chỉ cần xét **đúng 1** chuyến về ứng viên.
  - **Hình trên dữ liệu mẫu (`budget = 3.000.000`)**:
    `sorted_rets = [(QH204, 890k), (QH202, 1390k), (QH208, 1390k), (QH206, 1790k), (QH210, 2490k)]`.
    Xét 5 chuyến đi → 5 ứng viên: `(QH201, QH202, 2680k)`, `(QH203, QH202, 2980k)`, `(QH205, QH206, 2780k)`, `(QH207, QH204, 3080k - loại vì remain=810k < 890k)`, `(QH209, QH202, 2980k)` → thắng cuộc: `("QH203", "QH202", 2980000)`.
  - **Mã giả**:
    ```text
    sorted_rets <- sorted(rets, key=(giá, mã))
    ret_prices <- [giá trong sorted_rets]
    best <- None
    với mỗi (out_code, out_price) trong outs:
        remain <- budget - out_price
        pos <- bisect_right(ret_prices, remain) - 1
        nếu pos >= 0:
            first_idx <- bisect_left(ret_prices, ret_prices[pos])
            ret_code, ret_price <- sorted_rets[first_idx]
            cập nhật best theo better((out_code, ret_code, out_price + ret_price), best)
    trả best
    ```

## 4. Quy tắc cùng tổng; chạy tay giải pháp 2

- **Cách giữ quy tắc cùng tổng**:
  1. `sorted_rets` xếp theo `(giá, mã)`, nên trong mọi nhóm các chuyến về cùng giá, chuyến đứng đầu nhóm luôn có `mã` nhỏ nhất.
  2. Sau khi `pos = bisect_right(ret_prices, remain) - 1` xác định được mức giá về lớn nhất `max_ret_price = ret_prices[pos]`, gọi thêm `first_idx = bisect_left(ret_prices, max_ret_price)` để nhảy về đầu nhóm cùng giá, đảm bảo lấy đúng `ret_code` nhỏ nhất (ví dụ chọn `QH202` thay vì `QH208`).
  3. Khi so sánh ứng viên từ các chuyến đi khác nhau có cùng tổng, `better(cand, best)` so tiếp `(out_code, ret_code)`.
- **Chạy tay `bisect` cho chuyến `QH203` (`1.590.000`) với `budget = 3.000.000`**:
  - `ret_prices = [890000, 1390000, 1390000, 1790000, 2490000]`.
  - `remain = 3000000 - 1590000 = 1410000`.
  - `bisect_right(ret_prices, 1410000)` → trả `3` (sau `1390000` thứ hai) → `pos = 3 - 1 = 2`, `max_ret_price = ret_prices[2] = 1390000`.
  - `first_idx = bisect_left(ret_prices, 1390000)` → trả `1` → `sorted_rets[1] = ("QH202", 1390000)`.
  - Ứng viên thu được: `("QH203", "QH202", 2980000)`.

## 5. So sánh 5 tiêu chí và số đo

Gọi $n = |outs|$, $m = |rets|$:

| Tiêu chí | Giải pháp 1 (`best_pair_v1`) | Giải pháp 2 (`best_pair_v2`) |
|---|---|---|
| Thời gian (Big-O) | $O(n \cdot m)$ | $O(m \log m + n \log m)$ |
| Bộ nhớ phụ | $O(1)$ | $O(m)$ (lưu `sorted_rets` và `ret_prices`) |
| Độ dễ đọc | Rất dễ đọc (hai vòng lặp lồng) | Khá dễ đọc (sắp xếp + 2 lần `bisect`) |
| Dễ bảo trì | Cao | Cao, giữ đúng quy tắc cùng tổng nhờ `bisect_left` |
| Phù hợp bối cảnh | Kém trong ngày lễ (20.000 × 20.000 = 400 triệu cặp) | Rất phù hợp (20.000 chuyến mỗi chiều xong dưới 2 giây) |

Bảng số đo chức năng 5 (`sizes = (300, 600, 1200)`, ngân sách `4.000.000`, hạt giống `20`):

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 300 | 10.8 | 0.6 |
| 600 | 40.1 | 0.5 |
| 1200 | 161.6 | 1.1 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`).

## 6. Lựa chọn

Chọn **Giải pháp 2 (`best_pair_v2`)** làm mặc định cho Bamboo Airways vì:
- Với $n = 1.200$, Giải pháp 2 nhanh hơn **~147 lần** (`1.1 ms` vs `161.6 ms`), và với quy mô ngày lễ 20.000 chuyến mỗi chiều vẫn hoàn thành dưới 2 giây (Giải pháp 1 sẽ mất hàng chục giây).
- Giữ nguyên hai danh sách đầu vào `outs`, `rets`, chỉ tốn thêm $O(m)$ bộ nhớ phụ và bảo đảm kết quả trùng khớp 100% với Giải pháp 1 trên 300 bộ ngẫu nhiên.
