
# Phân tích và thiết kế: tồn kho Coolmate

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra tồn theo mã | `sku` (`str`, nhập từ bàn phím, chuẩn hóa `.strip().upper()`) | `<SKU>: tồn <k>` (kể cả khi tồn bằng `0`) | Bẫy 1 (tồn 0): vẫn in `<SKU>: tồn 0`; Bẫy 2 (chưa có mã): `Lỗi: Không có mã <SKU>` |
| 2. Nhập kho | Chuỗi `SKU xSỐ` (`str`, qua `parse`) | `Đã nhập <qty> <SKU>. Tồn: <tồn_mới>` (tạo mã mới nếu chưa có) | Bẫy 5 (sai dạng/số lượng ngoài 1..10.000): `Lỗi: Dòng hàng sai dạng: <dòng>` |
| 3. Xuất kho | Chuỗi `SKU xSỐ` (`str`, qua `parse`) | `Đã xuất <qty> <SKU>. Tồn: <tồn_còn_lại>` | Bẫy 1 (tồn không đủ, ví dụ còn 0 xuất 1): `Lỗi: Không đủ hàng <SKU> (còn <k>)`; Bẫy 2 (chưa có mã): `Lỗi: Không có mã <SKU>`; Bẫy 5 (sai dạng): `Lỗi: Dòng hàng sai dạng: <dòng>` |
| 4. Chọn giải pháp sổ tồn | `1` hoặc `2` (`str`) | `Đang dùng giải pháp <1\|2>, giữ <số_mã> mã.` | Bẫy 3 (đổi giữa chừng): toàn bộ mã và tồn giữ nguyên; Bẫy 5 (chọn khác `1`/`2`): `Lựa chọn không hợp lệ.` |
| 5. Đo so sánh hai giải pháp | Không nhập thêm (`SIZES = (2000, 4000, 8000)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Bẫy 4: giải pháp 2 với 100.000 mã hoàn thành trong ≤ 3 giây, hệ số tải ≤ 0,75 |
| 6. Thoát | Không nhập thêm | `Sổ tồn có <số_mã> mã. Tạm biệt!` và thoát vòng lặp | Menu chính nhập sai (ngoài `1`–`6`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo store = make_store(StockV1) với 6 mã SKU mẫu.
2. Lặp vô hạn:
   a. Gọi show_menu() in menu 6 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. Nếu choice == "1": đọc mã SKU, chuẩn hóa in hoa, gọi store.stock.qty(sku); lỗi ValueError -> in "Lỗi: ...".
   d. Nếu choice == "2": đọc dòng hàng, gọi parse(line) -> store.stock.add(sku, qty); lỗi ValueError -> in "Lỗi: ...".
   e. Nếu choice == "3": đọc dòng hàng, gọi parse(line) -> store.stock.take(sku, qty); lỗi ValueError -> in "Lỗi: ...".
   f. Nếu choice == "4": in menu phụ (1 hoặc 2); nếu hợp lệ gọi switch(store, StockV1/StockV2), ngược lại in "Lựa chọn không hợp lệ.".
   g. Nếu choice == "5": gọi benchmark((2000, 4000, 8000)) và in bảng ms.
   h. Nếu choice == "6": in "Sổ tồn có <size> mã. Tạm biệt!" và thoát vòng lặp.
   i. Trường hợp khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. Số đo trên máy của bạn

Đo `workload(cls, n)` (nhập $n$ mã, rồi $n$ lần xuất kho và $n$ lần tra cứu) trên Python 3.14.5, Windows 11 (`AMD64`):

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 2000 | 481.0 | 27.3 |
| 4000 | 1805.2 | 59.8 |
| 8000 | 7199.0 | 103.4 |

## 4. Giải pháp 1

Ý tưởng: Lưu danh sách `_rows` gồm các cặp `[sku, số_lượng]`. Mỗi thao tác `add`, `take`, `qty` gọi `_find_row(sku)` duyệt tuyến tính từ đầu danh sách đến khi gặp `row[0] == sku`.

Hình dữ liệu sau `make_store(StockV1)`:
```text
_rows = [
    ["AT-BASIC-M", 120],
    ["AT-BASIC-L", 80],
    ["QJ-SHORT-M", 45],
    ["TAT-COTTON", 300],
    ["AK-GIO-XL", 12],
    ["QL-JOG-L", 0],
]
```

Mã giả:
```text
hàm _find_row(sku):
    với mỗi row trong _rows:
        nếu row[0] == sku: trả row
    trả None
```
Số cặp bị duyệt mỗi thao tác (với $m$ mã trong kho): trung bình $m/2$ cặp nếu mã có sẵn, xấu nhất $m$ cặp (mã ở cuối hoặc chưa có) → $O(m)$.

## 5. Giải pháp 2 (các ô của bảng băm)

Ý tưởng: Tự cài bảng băm chaining gồm `_capacity` bucket (ban đầu `8`), dùng hàm băm đa thức cơ số 31 `h = h * 31 + ord(ch)` lấy phần dư `% _capacity`. Khi `size / capacity > 0.75`, gọi `_resize()` để gấp đôi `_capacity` và băm lại toàn bộ phần tử.

Hình dữ liệu sau `make_store(StockV2)` (6 mã, `_capacity = 8`, hệ số tải $6 / 8 = 0{,}75 \le 0{,}75$, chưa cần resize):
```text
Ô 0: [['QJ-SHORT-M', 45]]
Ô 1: [['TAT-COTTON', 300]]
Ô 2: []
Ô 3: [['AT-BASIC-L', 80]]
Ô 4: [['AT-BASIC-M', 120]]
Ô 5: []
Ô 6: []
Ô 7: [['AK-GIO-XL', 12], ['QL-JOG-L', 0]]
```

Mã giả:
```text
hàm add(sku, qty):
    bucket <- _buckets[_index(sku)]
    với mỗi pair trong bucket:
        nếu pair[0] == sku: pair[1] += qty; trả pair[1]
    thêm [sku, qty] vào bucket; _size += 1
    nếu _size / _capacity > 0.75: _resize()
    trả qty
```
Số cặp bị duyệt mỗi thao tác: nhờ hệ số tải $\alpha \le 0{,}75$, mỗi bucket trung bình chỉ có $\le 0{,}75$ cặp nên chi phí duyệt trung bình là $O(1)$ (khấu hao cho `add` khi tính cả `_resize` vẫn là $O(1)$).

## 6. So sánh 5 tiêu chí và lựa chọn

| Tiêu chí | Giải pháp 1 (`StockV1`) | Giải pháp 2 (`StockV2`) |
|---|---|---|
| Thời gian mỗi thao tác (Big-O) | $O(m)$ (toàn bộ `workload` mất $O(n^2)$) | $O(1)$ trung bình / khấu hao (toàn bộ `workload` mất $O(n)$) |
| Bộ nhớ phụ (Big-O) | $O(m)$ | $O(m)$ (thêm mảng bucket dung lượng $\le 2{,}67m$) |
| Kết quả đo (`n = 8000`) | 7199.0 ms | 103.4 ms (nhanh hơn ~70 lần) |
| Độ dễ đọc, bảo trì | Rất ngắn gọn, không cần hàm băm và `_resize` | Phức tạp hơn một chút do quản lý bucket và mở rộng bảng |
| Mức phù hợp với bối cảnh | Chỉ phù hợp kho rất nhỏ | Rất phù hợp kho Coolmate tăng mã nhanh, đáp ứng 100.000 mã trong < 3 giây |

Lựa chọn: Chọn **Giải pháp 2 (`StockV2`)** để vận hành thực tế vì đáp ứng tốt quy mô hàng chục đến hàng trăm nghìn SKU với chi phí $O(1)$ trung bình. Nếu được phép dùng `dict` có sẵn của Python, ta nên chọn **`dict`** (`sku -> tồn`) vì `dict` được cài bằng C trong CPython với open addressing tối ưu, chạy nhanh hơn nhiều so với bảng băm viết bằng Python thuần, ít lỗi và dễ bảo trì nhất.
