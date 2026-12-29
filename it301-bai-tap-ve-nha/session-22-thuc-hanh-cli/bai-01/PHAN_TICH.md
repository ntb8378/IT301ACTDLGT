# Phân tích và thiết kế: ghép sách dùng hết phiếu quà tặng Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sách | Không nhập thêm | Mỗi cuốn một dòng `<stt>. <mã> \| <tên> \| <giá>`, cuối cùng `Có <n> cuốn` | Kho rỗng: `Có 0 cuốn` |
| 2. Tìm hai cuốn cho một phiếu | `Giá trị phiếu` (`str`, số nguyên `1000..5000000`, cho phép dấu `.`) | `Phiếu <giá trị>: <mã1> <tên1> + <mã2> <tên2>` (cuốn trước trong kho in trước) | Bẫy 1 (1 cuốn 120k, phiếu 240k): `Phiếu 240.000đ: không có hai cuốn nào vừa đúng`; Bẫy 2 (2 cuốn 85k): `FH103 Số đỏ + FH105 Truyện Kiều`; Bẫy 3 (không cặp / kho rỗng): `không có hai cuốn nào vừa đúng`; Bẫy 4: `Lỗi: Số tiền phải là số nguyên từ 1000 đến 5000000`; Bẫy 5: 200.000 cuốn trong ≤ 2 giây |
| 3. Tìm cho nhiều phiếu | Chuỗi nhiều giá trị cách nhau bởi `;` (bỏ phần rỗng) | Mỗi phiếu một dòng như chức năng 2 theo đúng thứ tự nhập | Bẫy 4: rỗng/chỉ dấu `;` → `Lỗi: Chưa nhập phiếu nào`; phiếu thứ `k` sai → `Lỗi: Phiếu thứ <k>: Số tiền phải là số nguyên từ 1000 đến 5000000` (không in dòng nào trước đó) |
| 4. Thêm sách | `Mã sách` (`FH` + 3 chữ số), `Tên sách` (`1..40` ký tự), `Giá` (`1000..5000000`) | `Đã thêm <mã> \| <tên> \| <giá>` (thêm vào cuối `books` và tập `codes`) | Bẫy 4 (dữ liệu sai không thêm): sai mã → `Lỗi: Mã sách phải có dạng FH và 3 chữ số`; trùng mã → `Lỗi: Mã sách đã có: <mã>`; sai tên → `Lỗi: Tên sách phải có từ 1 đến 40 ký tự`; sai giá → `Lỗi: Số tiền phải là số nguyên từ 1000 đến 5000000` |
| 5. Thoát | Không nhập thêm | `Kho có <n> cuốn. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo books = make_books() (8 cuốn mẫu) và codes = {b[0] for b in books}.
2. Lặp vô hạn:
   a. Gọi show_menu() in 5 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip().
   c. choice == "1": duyệt books in "<stt>. <mã> | <tên> | <giá>" và "Có <len(books)> cuốn".
   d. choice == "2": đọc giá trị phiếu, gọi check_amount rồi find_pair(books, voucher) -> show_pair hoặc "Lỗi: ...".
   e. choice == "3": đọc chuỗi phiếu, gọi find_many(books, text) -> show_pair từng dòng hoặc "Lỗi: ...".
   f. choice == "4": đọc mã, tên, giá, gọi add_book(books, codes, ...) -> "Đã thêm ..." hoặc "Lỗi: ...".
   g. choice == "5": in "Kho có <len(books)> cuốn. Tạm biệt!" và thoát.
   h. Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. Các bước và lưu đồ của find_pair; chạy tay phiếu 200.000đ

**Các bước của `find_pair(books, voucher)`**:
- **B1**: Khởi tạo từ điển rỗng `seen_by_price = {}` (ánh xạ `giá -> cuốn gặp đầu tiên`).
- **B2**: Duyệt từng `book` trong `books`:
  - Tính giá bù cần tìm `need = voucher - book[2]`.
  - Nếu `need` đã có trong `seen_by_price`: trả ngay `(seen_by_price[need], book)` (`seen_by_price[need]` xuất hiện trước `book` trong kho).
  - Nếu `book[2]` chưa có trong `seen_by_price`: lưu `seen_by_price[book[2]] = book`.
- **B3**: Duyệt hết `books` không có cặp → trả `None`.

**Lưu đồ**:
```mermaid
flowchart TD
    S([Bắt đầu find_pair]) --> I[seen_by_price = rỗng]
    I --> L{Còn book trong books?}
    L -- Không --> NF([Trả None])
    L -- Có --> N[need = voucher - book giá]
    N --> C1{need trong seen_by_price?}
    C1 -- Có --> F([Trả seen need, book])
    C1 -- Không --> C2{book giá chưa có trong seen?}
    C2 -- Đúng --> A[seen book giá = book] --> L
    C2 -- Sai --> L
```

**Chạy tay với phiếu `200.000đ`** trên 8 cuốn mẫu:

| Cuốn đang xét | Giá cần tìm | Đã có trong từ điển? | Từ điển sau bước (`giá: mã`) |
|---|---|---|---|
| `FH101` (65.000) | `135.000` | Chưa | `{65000: FH101}` |
| `FH102` (120.000) | `80.000` | Chưa | `{65000: FH101, 120000: FH102}` |
| `FH103` (85.000) | `115.000` | Chưa | `{65000: FH101, 120000: FH102, 85000: FH103}` |
| `FH104` (135.000) | `65.000` | **Có (`FH101`)** → trả `(FH101, FH104)` | Dừng |

## 4. Tra trước, ghi sau; hai cuốn cùng giá

- **Vì sao phải tra trước rồi mới ghi? (Chạy tay phiếu `240.000đ` theo thứ tự ngược để thấy lỗi)**:
  - Nếu **ghi trước rồi mới tra**: khi xét tới `FH102` (`120.000đ`), ta ghi `seen[120000] = FH102` trước, sau đó mới tính `need = 240000 - 120000 = 120000` và tra `seen` → thấy ngay `FH102` và trả về `(FH102, FH102)` (ghép một cuốn với chính nó — vi phạm Bẫy 1!).
  - Khi **tra trước rồi mới ghi**: ở thời điểm xét `FH102`, `FH102` chưa nằm trong `seen_by_price` nên không thể tự ghép với chính nó; chỉ sau khi thêm `FH109` (`120.000đ`) ở cuối kho, khi xét `FH109` mới tìm thấy `FH102` trong `seen_by_price` và ghép đúng `(FH102, FH109)`.
- **Vì sao hai cuốn cùng giá vẫn tìm được?**
  - Xét phiếu `170.000đ` (`85.000đ + 85.000đ`): khi gặp cuốn đầu `FH103` (`85.000`), `85.000` chưa có trong từ điển nên không khớp và `FH103` được ghi vào `seen_by_price[85000]`. Khi gặp cuốn thứ hai `FH105` (`85.000`), bước **tra trước** tìm `need = 170000 - 85000 = 85000` thấy ngay `FH103` đang nằm trong từ điển và ghép đúng hai cuốn khác nhau `(FH103, FH105)`.

## 5. Số cặp của vét cạn và Big-O

Số cặp `i < j` mà thuật toán vét cạn phải thử trên kho $n$ cuốn là $\frac{n(n - 1)}{2}$:
- Với $n = 8$ cuốn: $\frac{8 \times 7}{2} = 28$ cặp.
- Với $n = 200.000$ cuốn: $\frac{200.000 \times 199.999}{2} = 19.999.900.000$ (~20 tỷ) cặp.

| Giải pháp | Thời gian (Big-O) | Bộ nhớ phụ (Big-O) |
|---|---|---|
| Vét cạn (thử mọi cặp) | $O(n^2)$ | $O(1)$ |
| Bảng băm một lượt (`find_pair`) | $O(n)$ trung bình (mỗi cuốn tra và ghi `dict` trong $O(1)$ trung bình) | $O(n)$ (lưu tối đa một đại diện cho mỗi mức giá khác nhau trong `seen_by_price`) |
