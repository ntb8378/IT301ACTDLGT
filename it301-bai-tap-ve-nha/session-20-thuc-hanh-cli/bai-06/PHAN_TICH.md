# Phân tích và thiết kế: tra bưu gửi VNPost

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bưu gửi trong kho | Không nhập thêm | Mỗi số hiệu một dòng `<vị trí>. <số hiệu>` (từ `0`), đã xếp tăng dần | Kho rỗng: không in dòng nào |
| 2. Nhận bưu gửi | `Số hiệu` (`str`, `EE` + 9 chữ số + `VN`, không phân biệt hoa thường) | `Đã nhận <số hiệu> ở vị trí <i>`, chèn vào cả `codes` và `code_set` | Bẫy 2 (nhỏ/lớn hơn mọi số hiệu): vị trí `0` hoặc `len(codes)`; Bẫy 3: `codes` luôn bằng `sorted(code_set)`; trùng số hiệu → `Lỗi: Số hiệu đã có: <số hiệu>`; sai dạng → `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN` |
| 3. Phát xong bưu gửi | `Số hiệu` (`str`) | `Đã phát <số hiệu>`, xóa khỏi cả `codes` và `code_set` | Bẫy 3: hai cấu trúc luôn khớp; không có số hiệu → `Lỗi: Không có số hiệu: <số hiệu>`; sai dạng → `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN` |
| 4. Kiểm tra hàng loạt | Chuỗi nhiều số hiệu cách nhau bởi khoảng trắng hoặc dấu `,` | `Có <k>/<n> số hiệu trong kho` và nếu thiếu thì thêm `Không có: <danh sách>` (giữ thứ tự nhập, dùng `has_list`) | Bẫy 4: chỉ cần một số hiệu sai dạng → báo lỗi cả lượt (`Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN`); chuỗi rỗng/chỉ dấu phẩy → `Lỗi: Chưa nhập số hiệu nào` |
| 5. Đo so sánh list và set | Không nhập thêm (`n = 100k, 200k, 400k`, `queries = 20000`) | Bảng `n \| list nhị phân (ms) \| set (ms) \| list (KB) \| set (KB)` | Bẫy 5: 60.000 lần tra trên 300.000 số hiệu xong trong ≤ 2 giây; `has_list` không dùng `in` hay vòng lặp |
| 6. Thoát | Không nhập thêm | `Kho còn <số_lượng> bưu gửi. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
1. Khởi tạo tracker = Tracker(make_codes()) với 8 bưu gửi mẫu.
2. Lặp vô hạn:
   a. Gọi show_menu() in 6 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. choice == "1": duyệt tracker.codes in "<idx>. <code>".
   d. choice == "2": đọc số hiệu, gọi tracker.add(...) -> in "Đã nhận <code> ở vị trí <pos>" hoặc "Lỗi: <msg>".
   e. choice == "3": đọc số hiệu, gọi tracker.deliver(...) -> in "Đã phát <code>" hoặc "Lỗi: <msg>".
   f. choice == "4": đọc chuỗi số hiệu, gọi tracker.batch(...) -> in "Có <k>/<n> số hiệu trong kho" (+ "Không có: ..."), hoặc "Lỗi: <msg>".
   g. choice == "5": gọi benchmark() và in bảng thời gian + KB.
   h. choice == "6": in "Kho còn <len(tracker.codes)> bưu gửi. Tạm biệt!" và thoát.
   i. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. has_list và deliver: giải thuật, chạy tay

**Giải thuật `has_list(code)`**:
- **B1**: Tính `idx = bisect_left(self.codes, code)`.
- **B2**: Kiểm tra điều kiện biên `idx < len(self.codes)` (tránh `IndexError` khi `code` lớn hơn mọi phần tử trong `codes` hoặc `codes` rỗng — Bẫy 1 & 2) VÀ `self.codes[idx] == code`.
- **B3**: Trả về `True`/`False`.

**Giải thuật `deliver(text)`**:
- **B1**: Chuẩn hóa và kiểm tra định dạng `code = check_code(text)`.
- **B2**: Kiểm tra tồn tại `if code not in self.code_set:` → ném `ValueError(f"Không có số hiệu: {code}")`.
- **B3**: Tìm vị trí trong list bằng `idx = bisect_left(self.codes, code)` ($O(\log n)$ thay vì `list.index` tốn $O(n)$).
- **B4**: Xóa ở cả hai cấu trúc: `self.codes.pop(idx)` và `self.code_set.remove(code)` để luôn giữ `codes == sorted(code_set)`.
- **B5**: Trả về `code`.

**Chạy tay `has_list` trên `make_codes()` (8 phần tử `0..7`)**:
1. Số hiệu **có trong kho**: `"EE100200388VN"`
   - `bisect_left`: `lo=0, hi=8` → `mid=4 ("EE100200410VN" >= "EE100200388VN") -> hi=4` → `mid=2 ("342" < "388") -> lo=3` → `mid=3 ("388" >= "388") -> hi=3`. Trả `idx = 3`.
   - Kiểm tra `3 < 8` (Đúng) và `codes[3] == "EE100200388VN"` (Đúng) → trả `True`.
2. Số hiệu **lớn hơn mọi số hiệu**: `"EE999999999VN"`
   - `bisect_left`: `lo=0, hi=8` → `mid=4 -> lo=5` → `mid=6 -> lo=7` → `mid=7 -> lo=8`. Trả `idx = 8`.
   - Kiểm tra `8 < 8` (Sai) → đoản mạch trả ngay `False`, không truy cập `codes[8]`.

## 4. Số đo và Big-O

| n | list nhị phân (ms) | set (ms) | list (KB) | set (KB) |
|---|---|---|---|---|
| 100000 | 20.8 | 3.4 | 781 | 4096 |
| 200000 | 21.4 | 3.5 | 1562 | 8192 |
| 400000 | 27.0 | 3.9 | 3125 | 16384 |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11 (`AMD64`), `queries = 20.000`, hạt giống `20`.

Bảng Big-O theo số bưu gửi $n$ trong kho:

| Thao tác | `list` xếp sẵn (`codes`) | `set` (`code_set`) |
|---|---|---|
| Tra cứu (`has_list` / `has_set`) | $O(\log n)$ | $O(1)$ trung bình |
| Nhận (`add`) | $O(\log n)$ tìm vị trí + $O(n)$ `insert` | $O(1)$ trung bình |
| Phát xong (`deliver`) | $O(\log n)$ tìm vị trí + $O(n)$ `pop` | $O(1)$ trung bình |
| Bộ nhớ cấu trúc (`sys.getsizeof`) | $\approx 8n$ byte (nhỏ hơn `set` **~5,2 lần** ở $n = 400.000$) | ~4–5 lần `list` do bảng băm phải giữ hệ số tải thấp |

## 5. Chọn list hay set

- **Khi nào nên chọn `list` xếp sẵn dù tra chậm hơn `set`?**
  1. Cần **in toàn bộ kho theo thứ tự tăng dần** (chức năng 1) mà không phải tốn $O(n \log n)$ chạy `sorted(code_set)` mỗi lần.
  2. Cần **tìm theo tiền tố / số hiệu kế tiếp hoặc trong khoảng `[A, B]`** (tìm nhị phân làm được trong $O(\log n)$, còn `set` phải duyệt cả $O(n)$).
  3. **Giới hạn RAM**: `list` chỉ tốn ~3,1 MB cho container 400.000 phần tử trong khi `set` tốn 16 MB (~5 lần).
- **Đề xuất cho bưu cục VNPost**:
  - Nếu bưu cục thường xuyên quét nhận/phát liên tục và kiểm tra hàng loạt trên hàng trăm nghìn bưu gửi (không yêu cầu in hết cả kho mỗi phút): nên ưu tiên **`set`** vì `add`, `deliver`, `has_set` đều đạt $O(1)$ trung bình (vài ms cho 20.000 lượt tra), tránh chi phí dịch chuyển mảng $O(n)$ khi `insert`/`pop`. Khi cần xuất danh sách cuối ca có thứ tự thì mới gọi `sorted(code_set)` một lần.
