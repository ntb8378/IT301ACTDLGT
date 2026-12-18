# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | `code`: `str`; `rating`: `int` hoặc `float` (`0 <= rating <= 5`) | `"Đã thêm <MÃ>: <rating> sao"` | Bẫy 1 (sai mã / khác kiểu): chuẩn hóa `.strip().upper()`, sai dạng báo `"Mã không hợp lệ: <MÃ>"`; Bẫy 2 (cùng điểm): mã nhỏ đứng trước; Bẫy 3 (điểm < 0 hoặc > 5): `"Điểm không hợp lệ: <rating>"`; trùng mã: `"Shop đã có: <MÃ>"` |
| `update` | `code`: `str`; `rating`: `int` hoặc `float` (`0 <= rating <= 5`) | `"Đã cập nhật <MÃ>: <cũ> -> <mới> sao"` | Bẫy 3 (điểm ngoài `[0, 5]`, kiểm tra trước): `"Điểm không hợp lệ: <rating>"`; không tồn tại mã: `"Không có shop <MÃ>"`; Bẫy 4 (đổi điểm làm đổi hạng): chuyển đúng vị trí mới, không trùng lặp, giữ nguyên số shop |
| `top` | `k`: `int` | `list[str]` gồm `k` dòng đầu dạng `"<hạng>. <MÃ> <điểm> sao"` | `k <= 0` hoặc bảng rỗng: `[]`; `k > len(table)`: trả về toàn bộ bảng hiện có |
| `rank_of` | `code`: `str` | `"<MÃ> đứng thứ <hạng>/<tổng>"` | Bẫy 1: chuẩn hóa `code` trước khi tra; không có shop: `"Không có shop <MÃ>"` |

## 2. Thiết kế dữ liệu và hàm so sánh

- **Cấu trúc lưu trữ**:
  - `self._table`: `list` các cặp `(norm_code, rating)` luôn được duy trì ở trạng thái **đã sắp xếp** theo thứ tự xếp hạng, giúp `top(k)` lấy kết quả ngay trong $O(k)$ mà không cần sắp xếp lại.
  - `self._ratings`: `dict` ánh xạ `norm_code -> rating`, giúp kiểm tra shop đã tồn tại hay chưa (`add`, `update`, `rank_of`) và lấy `old_rating` trong $O(1)$ trung bình.
- **Hàm so sánh "cặp a đứng trước cặp b"** (`_comes_before(a, b)` với `a = (code_a, rating_a)`, `b = (code_b, rating_b)`):
  - Bằng lời: `a` đứng trước `b` khi điểm của `a` **lớn hơn** điểm của `b`, hoặc hai shop **bằng điểm** nhưng mã của `a` **nhỏ hơn** mã của `b` theo thứ tự từ điển.
  - Mã giả:
    ```text
    hàm _comes_before(a, b):
        trả (a.rating > b.rating) hoặc (a.rating == b.rating và a.code < b.code)
    ```

## 3. Giải thuật update từng bước và lưu đồ

Các bước của `update(code, rating)`:
- **B1**: Kiểm tra điểm `rating` hợp lệ (`0 <= rating <= 5`, không phải `bool`). Nếu sai → trả `"Điểm không hợp lệ: <rating>"`.
- **B2**: Chuẩn hóa `norm_code = normalize(code)`. Kiểm tra `norm_code` có trong `self._ratings` không. Nếu không → trả `"Không có shop <norm_code>"`.
- **B3**: Lưu `old_rating = self._ratings[norm_code]`, tìm chỉ số `idx` của `norm_code` trong `self._table` và xóa khỏi `self._table` (`pop(idx)`).
- **B4**: Cập nhật `self._ratings[norm_code] = rating`.
- **B5**: Chèn `(norm_code, rating)` vào `self._table` bằng một lượt Insertion sort (thêm vào cuối rồi dịch chuyển phần tử đứng trước sang phải cho đến khi gặp vị trí đúng, không dùng `insert()`).
- **B6**: Trả `"Đã cập nhật <norm_code>: <old_rating> -> <rating> sao"`.

Lưu đồ:
```mermaid
flowchart TD
    S([Bắt đầu update]) --> C1{rating hợp lệ?}
    C1 -- Không --> E1([Trả Điểm không hợp lệ])
    C1 -- Có --> N1[norm_code = normalize code]
    N1 --> C2{norm_code trong _ratings?}
    C2 -- Không --> E2([Trả Không có shop])
    C2 -- Có --> R1[Tìm idx và pop khỏi _table]
    R1 --> R2[Cập nhật _ratings và chèn lại _table bằng Insertion pass]
    R2 --> OK([Trả Đã cập nhật])
```

**Vì sao phải bỏ shop khỏi bảng trước khi chèn lại?**
1. Nếu không bỏ bản ghi cũ trước khi chèn bản ghi mới, cùng một shop sẽ xuất hiện **hai lần** trong bảng (Bẫy 4) và làm sai kích thước bảng cũng như hạng các shop khác.
2. Khi điểm thay đổi (có thể tăng làm shop leo lên đầu hoặc giảm làm shop tụt xuống cuối), bỏ ra ngoài rồi thực hiện một lượt chèn chuẩn giúp dùng chung đúng một hàm `_insert_sorted` cho cả `add` và `update`, đảm bảo bảng luôn có đúng 1 bản ghi cho mỗi shop và luôn đúng thứ tự.

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| 1. `add("SL101", 4.6)` | `Đã thêm SL101: 4.6 sao` | `[("SL101", 4.6)]` |
| 2. `add("SL102", 4.9)` | `Đã thêm SL102: 4.9 sao` | `[("SL102", 4.9), ("SL101", 4.6)]` |
| 3. `add(" sl103 ", 4.6)` | `Đã thêm SL103: 4.6 sao` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| 4. `add("SL1A4", 4.0)` | `Mã không hợp lệ: SL1A4` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| 5. `add("SL104", 5.3)` | `Điểm không hợp lệ: 5.3` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| 6. `add("SL101", 3.0)` | `Shop đã có: SL101` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| 7. `add("SL105", 3.8)` | `Đã thêm SL105: 3.8 sao` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6), ("SL105", 3.8)]` |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `add(" sl101 ", 3.0)` khi đã có `SL101`, `add("SL10", 4.0)` (Bẫy 1) | `"Shop đã có: SL101"`, `"Mã không hợp lệ: SL10"` | `"Shop đã có: SL101"`, `"Mã không hợp lệ: SL10"` |
| `add` ba shop `("SL109", 4.6), ("SL101", 4.6), ("SL105", 4.6)` rồi `top(3)` (Bẫy 2) | `["1. SL101 4.6 sao", "2. SL105 4.6 sao", "3. SL109 4.6 sao"]` | `["1. SL101 4.6 sao", "2. SL105 4.6 sao", "3. SL109 4.6 sao"]` |
| `add("SL104", 5.3)`, `add("SL105", -1)`, `update("SL101", 7)` (Bẫy 3) | `"Điểm không hợp lệ: 5.3"`, `"-1"`, `"7"`, bảng không đổi | Đạt trong `test_ma_va_diem_khong_hop_le_trung` & `test_cap_nhat_doi_vi_tri` |
| `update("SL103", 5.0)` rồi `update("SL102", 1.0)` (Bẫy 4) | `"SL103 đứng thứ 1/3"`, `top(5)` có đúng 3 shop đúng thứ tự | Đạt trong `test_cap_nhat_doi_vi_tri` |
| `top(0)`, `top(-3)`, `rank_of("SL777")` | `[]`, `[]`, `"Không có shop SL777"` | Đạt trong `test_k_bien` |
| 1.000 shop + 2.000 lần `update` ngẫu nhiên (Bẫy 5) | Xong trong < 3 giây, `len(top(5000)) == 1000`, `top(5)` khớp `sorted` | Đạt (toàn bộ 6/6 test pass trong 0.38s) |

## 6. Độ phức tạp

Gọi $n$ là số shop hiện có trong bảng:

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `add(code, rating)` | $O(n)$ — kiểm tra mã/điểm/trùng mất $O(1)$ trung bình nhờ `_ratings`, bước dịch phần tử chèn vào `_table` tốn $O(n)$ xấu nhất (khi shop mới đứng đầu bảng) | $O(n)$ tổng thể để giữ `_table` và `_ratings` ($O(1)$ cho mỗi lần gọi) |
| `update(code, rating)` | $O(n)$ — tra `_ratings` mất $O(1)$, tìm `idx` + `pop(idx)` + chèn lại bằng Insertion pass đều tối đa $O(n)$ | $O(1)$ bộ nhớ phụ ngoài cấu trúc bảng $O(n)$ sẵn có |
| `top(k)` | $O(\min(k, n))$ — vì `_table` đã xếp sẵn, chỉ cắt `k` phần tử đầu và tạo chuỗi kết quả | $O(\min(k, n))$ cho danh sách chuỗi kết quả |
| `rank_of(code)` | $O(n)$ — tra tồn tại $O(1)$ trong `_ratings`, sau đó duyệt tuyến tính `_table` tìm `idx` | $O(1)$ |

**So sánh với việc xếp lại cả bảng bằng Insertion sort sau mỗi lần cập nhật**:
- Xếp lại cả bảng bằng Insertion sort tốn $O(n^2)$ cho mỗi lần `add`/`update` (với 1.000 shop và 2.000 lần cập nhật sẽ lên tới $\approx 2000 \times \frac{1000^2}{4} \approx 5 \times 10^8$ phép tính, chậm hơn hàng trăm lần).
- Giữ bảng luôn ở trạng thái đã xếp và chỉ chèn đúng một phần tử giúp mỗi lần `add`/`update` chỉ tốn $O(n)$, nên 1.000 shop + 2.000 lần cập nhật chạy xong chỉ trong khoảng phần nhỏ của giây.
