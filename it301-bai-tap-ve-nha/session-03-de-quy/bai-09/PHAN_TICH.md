# Phân tích và thiết kế: tra cứu giao dịch theo mã

Bản tham khảo có hỗ trợ AI.

## 1. Input / Output

Cả ba hàm nhận danh sách chuỗi mã và một chuỗi cần tìm. Khi so sánh, mã được bỏ khoảng trắng hai đầu và đổi sang chữ hoa. Hai hàm đệ quy nhận thêm vị trí nguyên không âm, mặc định bằng 0.

- `find_transaction` trả về vị trí từ 0 của mã khớp đầu tiên kể từ index. Nó trả -1 khi không có mã hoặc danh sách rỗng.
- `count_matches` trả về số mã khớp kể từ index, kể cả mã trùng. Nếu không có thì trả 0.
- `search_message` in mã đã chuẩn hóa trong chuỗi trả về. Dòng hiển thị bằng vị trí cộng 1. Nếu mã trùng thì báo số lần xuất hiện. Mã trống và mã không tìm thấy có thông báo riêng. Danh sách 600 dòng vẫn dùng cùng giao diện.

## 2. Ba câu hỏi kiểm tra

Với hàm tìm vị trí, cơ sở là đã hết danh sách (trả -1) hoặc mã hiện tại khớp (trả index). Khi không khớp, lấy nguyên kết quả từ lời gọi nhỏ hơn vì chỉ số vẫn tính trên cùng danh sách gốc. Mỗi lời gọi tăng index thêm 1.

Với hàm đếm, cơ sở là hết danh sách thì trả 0. Ở mỗi vị trí, cộng 1 nếu mã khớp hoặc cộng 0 nếu không, rồi cộng số lượt ở phần sau. Index tăng thêm 1 nên cuối cùng tới cuối danh sách.

## 3. Cắt list và truyền vị trí

Trong một lần duyệt đến hết, cắt codes[1:] sao chép (n - 1) + (n - 2) + … + 0 = n(n - 1)/2 phần tử. Truyền vị trí sao chép 0 phần tử vì mọi lời gọi dùng chung danh sách.

## 4. Chạy tay

Tìm C trong [A, B, C]. Lời gọi index 0 thấy A khác C, gọi index 1. Lời gọi index 1 thấy B khác C, gọi index 2. Lời gọi index 2 thấy C khớp, trả 2. Khi quay lên, khung index 1 rồi index 0 đều trả nguyên 2.

## 5. Call stack và dữ liệu thử

Nếu mã đầu tiên nằm ở dòng 600, đáy đến đỉnh của call stack là các khung find_transaction với index 0, 1, …, 598, 599. Có 600 khung cùng tồn tại. Khung 599 trả 599 rồi giá trị đi ngược về khung đầu. Với 5.000 giao dịch, việc duyệt sâu có thể vượt giới hạn đệ quy của CPython. Nếu triển khai cho dữ liệu lớn hơn, dùng vòng lặp hoặc thiết kế lại giới hạn dữ liệu thay vì chỉ tăng giới hạn đệ quy.

| Đầu vào thử | Kỳ vọng tính tay | Kết quả chạy thật |
|---|---|---|
| Dữ liệu mẫu, mã MM2403 | Tìm thấy MM2403 ở dòng 3. | Tìm thấy MM2403 ở dòng 3. |
| Dữ liệu mẫu, mã mm2405 có khoảng trắng | Tìm thấy MM2405 ở dòng 5. | Tìm thấy MM2405 ở dòng 5. |
| Dữ liệu mẫu, mã MM2402 | Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng). | Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng). |
| Dữ liệu mẫu, mã MM9999 | Không tìm thấy giao dịch MM9999. | Không tìm thấy giao dịch MM9999. |
| Danh sách rỗng, mã MM2401 | Không tìm thấy giao dịch MM2401. | Không tìm thấy giao dịch MM2401. |
| Dữ liệu mẫu, mã chỉ chứa khoảng trắng | Mã giao dịch trống, vui lòng nhập lại. | Mã giao dịch trống, vui lòng nhập lại. |
| 600 mã từ MM00000 đến MM00599, tìm MM00599 | find_transaction trả 599 | 599 |

## 6. Độ phức tạp

Với độ dài mã cố định, cả ba hàm mất O(n) thời gian và O(n) bộ nhớ phụ trong trường hợp xấu nhất do call stack. Hai lần duyệt của search_message diễn ra nối tiếp nên các khung của lần tìm được giải phóng trước khi lần đếm bắt đầu.

Tính từ index 0, nếu tìm thấy ở vị trí p, hàm tìm có p + 1 lời gọi, hàm đếm có n + 1 lời gọi kể cả cơ sở. Tổng là n + p + 2, tối đa 2n + 1. Nếu mã không có thì chỉ chạy n + 1 lời gọi của hàm tìm. Nếu mã trống thì không gọi hàm đệ quy.
