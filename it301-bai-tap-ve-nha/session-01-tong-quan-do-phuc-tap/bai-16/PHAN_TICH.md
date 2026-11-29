# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_orders_v1(ours, carrier)` | Hai danh sách chuỗi mã đơn (`list[str]`) | `True` nếu sau khi chuẩn hóa, mỗi mã xuất hiện cùng số lần ở hai bên | Khác thứ tự hoặc cách viết vẫn có thể khớp. Lệch số đơn, sai mã hoặc sai số lần xuất hiện thì trả `False`. Hai danh sách rỗng trả `True`. |
| `same_orders_v2(ours, carrier)` | Hai danh sách chuỗi mã đơn (`list[str]`) | Cùng kết quả với `same_orders_v1` | Xử lý các trường hợp như `same_orders_v1`. Hai hàm đều giữ nguyên danh sách đầu vào. |
| `reconcile_message(ours, carrier)` | Hai danh sách chuỗi mã đơn (`list[str]`) | Chuỗi thông báo, chẳng hạn `Khớp 5 đơn.` hoặc `Khớp 50000 đơn.` | Khác số đơn thì báo `Lệch: số đơn khác nhau (5 và 4).` với số lượng tương ứng. Cùng số đơn nhưng sai mã hoặc sai số lần xuất hiện thì báo `Lệch: có mã đơn không khớp.`. Hai danh sách rỗng thì báo `Chưa có đơn để đối soát.` |

## 2. Giải pháp 1

**Ý tưởng.** Duyệt từng mã bên Shopee và tìm một mã tương ứng bên vận chuyển sau khi chuẩn hóa. Mỗi vị trí bên vận chuyển chỉ được ghép một lần, nên cách này kiểm tra được cả số lần xuất hiện của mã trùng.

**Minh họa trên ví dụ ngày 11/11.** Các mã `DH9001`, `DH9002`, `DH9003`, `DH9004`, `DH9005` bên Shopee lần lượt ghép với các vị trí 2, 4, 1, 5, 3 bên vận chuyển. Vị trí được tính từ 1. Chẳng hạn, mã `" dh9001"` ở vị trí 2 trở thành `"DH9001"` sau khi chuẩn hóa. Cả năm mã đều ghép được nên hàm trả về `True`.

**Mã giả**

```text
Nếu hai danh sách khác độ dài, trả về False
Chuẩn hóa các mã của bên vận chuyển
Đánh dấu tất cả vị trí bên vận chuyển là chưa dùng

Với mỗi mã bên Shopee:
    Chuẩn hóa mã đang xét
    Tìm một vị trí chưa dùng bên vận chuyển có cùng mã
    Nếu không tìm thấy, trả về False
    Đánh dấu vị trí vừa tìm được là đã dùng

Trả về True
```

## 3. Giải pháp 2

**Ý tưởng.** Tạo hai danh sách mới gồm các mã đã chuẩn hóa, rồi sắp xếp cả hai. Nếu hai bên có đúng cùng số lần xuất hiện của từng mã, hai bản đã sắp xếp sẽ giống nhau ở mọi vị trí.

**Minh họa trên ví dụ ngày 11/11.** Sau khi chuẩn hóa và sắp xếp, cả hai bên đều cho `["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`. Hai danh sách giống nhau nên hàm trả về `True`.

**Mã giả**

```text
Nếu hai danh sách khác độ dài, trả về False
Tạo bản mới đã chuẩn hóa và sắp xếp cho bên Shopee
Tạo bản mới đã chuẩn hóa và sắp xếp cho bên vận chuyển
Trả về kết quả so sánh hai bản
```

## 4. Đo thời gian bằng timeit

Hai bên có cùng mã nhưng khác thứ tự. Danh sách bên vận chuyển được xáo trước khi đo bằng `Random(16)`. Với mỗi kích thước, mỗi hàm được đo 5 lần, mỗi lần gọi hàm một lượt. Bảng ghi số đo nhỏ nhất. Thời gian tạo và xáo dữ liệu nằm ngoài phép đo.

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
| 1.000 | 0,052135 | 0,000906 |
| 2.000 | 0,217324 | 0,001686 |
| 4.000 | 0,922990 | 0,003500 |

**Phiên bản Python và máy đo.** Python 3.14.5, Windows 11 build 26300, kiến trúc AMD64.

## 5. So sánh

Gọi `n` là số đơn mỗi bên và xem độ dài mã đơn là cố định khi phân tích Big-O.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` trong trường hợp xấu nhất vì mỗi mã có thể phải quét tới `n` vị trí | `O(n log n)` trong trường hợp xấu nhất. Sắp xếp là bước tốn thời gian nhất. |
| Bộ nhớ phụ (Big-O) | `O(n)` cho danh sách mã đã chuẩn hóa và dấu đã ghép | `O(n)` cho hai danh sách mới |
| Kết quả đo | Ở 4.000 đơn mỗi bên, mất 0,922990 giây | Ở cùng kích thước, mất 0,003500 giây |
| Dễ đọc, dễ bảo trì | Phải theo dõi cả mã đang xét và các vị trí đã ghép | Có ba bước rõ ràng là chuẩn hóa, sắp xếp và so sánh |
| Phù hợp với bối cảnh | Dễ chạy tay với ví dụ nhỏ | Phù hợp với số đơn lớn và giữ nguyên hai danh sách đầu vào |

**Giải pháp được chọn và lý do.** `reconcile_message` gọi `same_orders_v2`. Cách sắp xếp nhanh hơn ở cả ba kích thước đã đo. Bộ kiểm tra cũng xác nhận hàm thông báo xử lý được 50.000 đơn mỗi bên trong giới hạn 3 giây.

## 6. Chạy tay

Bên Shopee có `["DH9001", "DH9001", "DH9002"]`. Bên vận chuyển có `["DH9001", "DH9002", "DH9002"]`.

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | Hai bên cùng có 3 đơn. Ban đầu chưa có vị trí nào được ghép. | Hai bên cùng có 3 đơn. Chuẩn hóa rồi sắp xếp, cả hai danh sách giữ thứ tự như trên. |
| 2 | Ghép `DH9001` đầu tiên bên Shopee với vị trí 1 bên vận chuyển. Đánh dấu vị trí này đã dùng. | So sánh vị trí 1, cả hai đều là `DH9001`. |
| 3 | Xét `DH9001` thứ hai. Vị trí 1 đã dùng, còn hai vị trí kia đều là `DH9002`. Không tìm được mã để ghép nên trả về `False`. | So sánh vị trí 2, bên Shopee là `DH9001` còn bên vận chuyển là `DH9002`. Hai mã khác nhau nên trả về `False`. |