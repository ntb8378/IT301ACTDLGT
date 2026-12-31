# Phân tích và thiết kế: đếm bước tìm giá vé Traveloka

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách giá | Không nhập | `Giá vé (nghìn đồng): ...` và `Có 10 chuyến` | Không có |
| 2. Tìm một giá vé | Chuỗi giá, phải là số nguyên 1..99999 | `Giá <g>: tuần tự ... sau <a> bước | nhị phân ... sau <b> bước`; vị trí đếm từ 1 | `Lỗi: Giá vé phải là số nguyên từ 1 đến 99999` |
| 3. Bảng số bước | Từ 2 đến 6 kích thước, kích thước đầu 1..1000000, mỗi n sau gấp đôi n trước | Một dòng cho mỗi kích thước; hai dòng cuối cho tỉ lệ/gấp đôi bước | Ba thông báo lỗi trong đề |
| 4. Thoát | Không nhập | `Tạm biệt!` | Lựa chọn khác in lỗi menu |

## 2. Luồng chương trình

Mã giả:

```text
khởi tạo danh_sach = make_prices()
lặp:
    in menu
    đọc lựa_chọn
    nếu 1: in danh_sach và số chuyến
    nếu 2: đọc giá; thử parse_price; tìm tuần tự và nhị phân; in kết quả hoặc lỗi
    nếu 3: đọc chuỗi kích thước; thử parse_sizes và step_table; in từng dòng và dòng gấp đôi
    nếu 4: in "Tạm biệt!" rồi kết thúc
    ngược lại: in thông báo lựa chọn không hợp lệ
```

Trong `linear_steps`, vòng mỗi phần tử và dừng tại mức trùng đầu tiên. Trong `binary_steps`, giữ nửa trái khi `prices[mid] >= target`, nên khoảng tìm liên tục thu hẹp về vị trí đầu tiên.

## 3. Chạy tay binary_steps

| Giá cần tìm | Bước | lo | hi | mid | prices[mid] | Nhánh |
|---|---|---|---|---|---|---|
| 1250 | 1 | 0 | 10 | 5 | 1250 | `hi = 5` |
| 1250 | 2 | 0 | 5 | 2 | 950 | `lo = 3` |
| 1250 | 3 | 3 | 5 | 4 | 1250 | `hi = 4` |
| 1250 | 4 | 3 | 4 | 3 | 1120 | `lo = 4` |
| 1000 | 1 | 0 | 10 | 5 | 1250 | `hi = 5` |
| 1000 | 2 | 0 | 5 | 2 | 950 | `lo = 3` |
| 1000 | 3 | 3 | 5 | 4 | 1250 | `hi = 4` |
| 1000 | 4 | 3 | 4 | 3 | 1120 | `hi = 3` |

## 4. Vì sao ra vị trí đầu tiên

Điều kiện `prices[mid] < target` chỉ dịch `lo` sang phải khi phần tử đang xét nhỏ hơn target. Khi `prices[mid]` bằng target, ta vẫn dịch `hi = mid`, giữ khả năng có phần tử bằng target ở bên trái. Sau vòng lặp, `lo` là đầu đoạn các mức không nhỏ hơn target; vì vậy nó trỏ tới vị trí đầu tiên của target.

Nếu đổi thành `prices[mid] <= target` thì logic trở thành tìm phần tử lớn hơn target (vị trí chèn bên phải). Với dữ liệu trùng, nó có thể trả -1 nếu kết thúc đúng tại phần tử sau cùng của danh sách thay vì phần tử đầu của target.

## 5. Bảng số bước và kết luận độ phức tạp

| n | Tuần tự | Nhị phân |
|---|---|---|
| 1000 | 1000 | 9 |
| 2000 | 2000 | 10 |
| 4000 | 4000 | 11 |
| 8000 | 8000 | 12 |

Tìm tuần tự trong trường hợp xấu nhất có độ phức tạp `O(n)`: mỗi phần tử đều được xem một lần và số bước xấp xỉ n. Tìm nhị phân có `O(log n)`: mỗi vòng loại bỏ nửa khoảng; khi n gấp đôi chỉ thêm khoảng 1 bước.

Đếm bước là thước đo xác định trên cùng dữ liệu, không phụ thuộc tốc độ CPU hay hệ điều hành, nên kết luận không thay đổi theo máy. Thời gian đồng hồ bị ảnh hưởng bởi CPU, tải hệ thống, phiên bản Python và đo đạc; vì vậy thời gian thay đổi trên các máy.
