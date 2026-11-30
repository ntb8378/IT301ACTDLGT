# Phân tích và thiết kế: kiểm tra voucher Lazada
## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả và trường hợp biên |
|---|---|---|
| Xem lô | Chọn toàn bộ hoặc nhập k nguyên dương | In mã và giá trị. Xem toàn bộ có dòng tổng. Xem gần nhất in tối đa k voucher, mới nhất trước. Lô rỗng báo `Lô voucher đang trống.`. k sai báo `Lỗi: Số voucher phải là số nguyên dương`. |
| Phát thêm | Mã gồm 8 ký tự chữ hoặc số, bắt đầu bằng LZ, và giá trị 10, 20, 50 hoặc 100 | Thêm vào cuối lô, kể cả mã trùng. Mã sai báo `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`. Giá trị sai báo `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)`. |
| Kiểm tra | Chọn một trong hai giải pháp | Mỗi mã trùng in một lần kèm số lượt, theo mã tăng dần. Lô rỗng, lô một phần tử hoặc không có trùng in `Không có mã trùng.`. Thứ tự lô không đổi. |
| Đo | Chọn mục 4 | In thời gian hai giải pháp và tỉ lệ so với kích thước trước. |
| Thoát và mục sai | Lựa chọn menu | Mục 5 in `Đã khóa lô voucher. Tạm biệt!`. Menu phụ sai in `Lựa chọn không hợp lệ.`. Menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. |

## 2. Luồng chương trình

Tạo lô mẫu, hiển thị menu và đọc lựa chọn. Chức năng xem chỉ đọc lô. Chức năng phát kiểm tra mã và giá trị trước khi thêm. Chức năng dò trùng gọi giải pháp đã chọn, rồi định dạng danh sách kết quả. Chức năng đo tạo lô thử cho từng kích thước. Sau mỗi thao tác hoặc lỗi nhập, quay về menu chính. Chọn 5 để thoát.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

Tách cột mã rồi duyệt từng vị trí. Chỉ đếm trên toàn lô nếu vị trí đó là lần xuất hiện đầu tiên của mã. Lô mẫu có mã LZ8K2Q1A ở vị trí 1, 3, 7 và LZ3M9P0B ở vị trí 2, 5, tính từ 1. Tại vị trí 1 ghi nhận 3 lượt, tại vị trí 2 ghi nhận 2 lượt. Các lần lặp lại được bỏ qua. Sau khi sắp xếp kết quả, cặp LZ3M9P0B đứng trước LZ8K2Q1A.

    Tách mã thành một danh sách mới
    Với mỗi vị trí và mã:
        Nếu đây là lần xuất hiện đầu tiên:
            Đếm mã trong danh sách
            Nếu đếm được ít nhất hai, thêm cặp mã và số lượt
    Sắp xếp các cặp theo mã rồi trả về

### Giải pháp 2

Sắp xếp bản sao cột mã để mã giống nhau đứng cạnh nhau. Lô mẫu thành các nhóm theo thứ tự LZ1X5W6D (1), LZ3M9P0B (2), LZ7T4R2C (1), LZ8K2Q1A (3). Khi sang mã mới thì chốt nhóm cũ. Sau vòng lặp phải chốt cả nhóm LZ8K2Q1A ở cuối.

    Sao chép và sắp xếp cột mã
    Duyệt các mã theo thứ tự, đếm độ dài của nhóm hiện tại
    Khi đổi mã, lưu nhóm trước nếu có ít nhất hai lượt
    Sau khi duyệt xong, lưu nhóm cuối theo cùng điều kiện
    Trả về các nhóm đã lưu

## 4. So sánh

Gọi n là số voucher. Cả hai cách giữ nguyên lô gốc.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n²) do dò và đếm lặp lại. 295,112 ms ở 4.000 voucher. | O(n log n) trường hợp xấu nhất do sắp xếp. 0,497 ms ở 4.000 voucher. |
| Bộ nhớ phụ | O(n) cho cột mã và kết quả | O(n) cho cột mã đã sắp và kết quả |
| Độ dễ đọc | Dễ thấy mỗi mã được đếm ra sao | Cần hiểu cách nhóm các mã liên tiếp |
| Dễ bảo trì | Cần giữ điều kiện chỉ đếm lần xuất hiện đầu | Cần giữ bước chốt nhóm cuối |
| Phù hợp lô 200.000 mã | Chi phí dò lặp quá lớn | Bộ kiểm tra 200.000 voucher đạt giới hạn 2 giây |

Máy đo chạy Windows, AMD Ryzen 5 5500U, Python 3.14.5. Mỗi số đo là một lời gọi bằng timeit, với lô được tạo trước khi tính giờ.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 17,178 | 0,218 |
| 2.000 | 76,503 (×4,5) | 0,261 (×1,2) |
| 4.000 | 295,112 (×3,9) | 0,497 (×1,9) |

Chọn giải pháp 2 cho lô 200.000 voucher vì nó chỉ sắp xếp một lần rồi duyệt các nhóm. Ở phép đo này giải pháp 1 tăng gần bốn lần khi n gấp đôi, còn giải pháp 2 tăng ít hơn và vượt qua kiểm tra giới hạn thời gian. Số đo ngắn có thể dao động, nên cần đọc cùng phân tích Big-O.

