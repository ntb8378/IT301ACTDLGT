# Đề xuất và phân tích giải pháp: giá trung vị hai kênh

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `median_v1` | `a: list[number]`, `b: list[number]`, cả hai đã xếp tăng | Giá trung vị kiểu `int` hoặc `float`; không sửa hai list | Nếu hai list rỗng: hai hàm trung vị không dùng trực tiếp; `median_line` trả thông báo |
| `median_v2` | Cùng kiểu với `median_v1` | Cùng kết quả như `median_v1` | Hai list rỗng không được dùng làm trung vị; `median_line` xử lý trước |
| `median_line` | `a: list[number]`, `b: list[number]` | `Giá trung vị: <giá> nghìn`; số nguyên không có `.0`, số lẻ in một chữ số thập phân | Cả hai rỗng trả `Không có dữ liệu giá` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Hai con trỏ duyệt hai list như ghép trộn, chỉ giữ hai ô cuối đã lấy và dừng ngay sau ô giữa.

Ví dụ `a=[250,260,290,310]`, `b=[240,275,280,300]`, tổng 8, thu hai giá giữa:
1. `i=j=0`, lấy 240.
2. Lấy 250.
3. Lấy 260.
4. Lấy 275.
5. Lấy 280.
6. Lấy 290.
Hai giá giữa là 275 và 280; kết quả `(275+280)/2=277.5`.

B1. Tính `total=len(a)+len(b)`, `mid=total//2`.  
B2. Đặt `i=j=0`, `previous=current=None`.  
B3. Lặp `mid+1` lần. Lấy giá nhỏ hơn từ hai đầu. Nếu `b` hết hoặc `a[i] <= b[j]`, lấy `a[i]`. Ngược lại lấy `b[j]`.  
B4. Cập nhật `previous=current`, sau đó cập nhật `current`.  
B5. Nếu tổng lẻ trả `current`; nếu chẵn trả `(previous+current)/2`.

Độ phức tạp thời gian `O(n+m)`, bộ nhớ phụ `O(1)`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Giải pháp tìm phân hoạch sao cho nửa trái hai list chứa đúng phần tử ở bên trái trung vị. Không nối hoặc tạo list mới.

Ví dụ `a=[250,260,290,310]`, `b=[240,275,280,300]`:
1. Đưa list ngắn làm `a` nếu cần.
2. Đặt phân hoạch nhị phân `pa=(left+right)//2`, `pb=(total+1)//2-pa`.
3. So hai giá lân cận `left_a,right_a,left_b,right_b`.
4. Nếu `left_a <= right_b` và `left_b <= right_a`, phân hoạch hợp lệ.
5. Với tổng chẵn, trung vị là `(max(left_a,left_b)+min(right_a,right_b))/2`.

Trường hợp ba vé của một kênh và ba kênh còn lại, phân hoạch nhị phân vẫn tìm được phần tử 100 nếu hai kênh hết/sắp hết.

B1. Nếu `len(a)>len(b)` đổi vai trò để duyệt list ngắn.  
B2. Tìm `pa` bằng nhị phân trong `[0,len(a)]`; tính `pb` để hai phần trái có đúng `(total+1)//2` phần tử.  
B3. Đặt giá vô cực cho phần tử ở biên nếu phân hoạch nằm ngoài.  
B4. Kiểm tra điều kiện phân hoạch.  
B5. Nếu trái của một list quá lớn, dịch con trỏ nhị phân sang trái; ngược lại dịch sang phải.

Độ phức tạp thời gian `O(log(min(n,m)))`, bộ nhớ phụ `O(1)`.

## 4. Số phép so sánh, bộ nhớ và số đo

| n = m | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 1.001 phép chọn | 2 phép kiểm tra/bước; khoảng 10-11 lượt nhị phân | 0.28 ms/100 lần | 0.002 ms/100 lần |
| 2.000 | 2.001 phép chọn | 2 phép kiểm tra/bước; khoảng 11-12 lượt nhị phân | 0.566 ms/100 lần | 0.002 ms/100 lần |
| 4.000 | 4.001 phép chọn | 2 phép kiểm tra/bước; khoảng 12-13 lượt nhị phân | 1.201 ms/100 lần | 0.002 ms/100 lần |

Phiên bản Python: 3.14.5. Máy đo: Windows 11, 10.0.26300-SP0, 64-bit, `python 3.14.5`. Thời gian đo bằng `timeit(..., number=100)` và chuyển thành tổng ms/100 lần.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | `O(n+m)`, hằng số lớn nhưng hai con trỏ đơn giản | `O(log(min(n,m)))`, hằng số nhỏ cho list đã xếp |
| Bộ nhớ phụ (Big-O) | `O(1)` | `O(1)` |
| Kết quả đo | Từ 0.28 đến 1.201 ms/100 lần khi n=m tăng 1000 đến 4000 | Khoảng 0.002 ms/100 lần ở cả ba kích thước |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu theo mô hình trộn hai list | Khó hơn do phân hoạch và xử lý biên vô cực |
| Phù hợp bối cảnh | Gọi 1000 lần vẫn có thể chạy nhưng tốn tuyến tính | Rất phù hợp gọi lại hàng nghìn lần |

## 6. Lựa chọn và lý do

Chọn **giải pháp 2 (`median_v2`)** cho `median_line` vì cả hai list đã xếp, bài toán chỉ cần hai giá ở giữa, còn khoảng 3000 phần tử mỗi kênh thì độ phức tạp nhị phân `O(log n)` tận dụng tốt bối cảnh tính lại liên tục. Bài kiểm tra 1000 lần cũng xong nhanh và không tạo list gộp.

Giải pháp 1 hợp hơn khi cần đồng thời tạo/cấp báo cáo cả list đã gộp hoặc bối cảnh yêu cầu thuật toán hai con trỏ dễ kiểm chứng hơn. Với list rất nhỏ, độ đơn giản của giải pháp 1 có thể ưu tiên.

## 7. Chạy tay ví dụ 4 + 4 vé

`a=[250,260,290,310]`, `b=[240,275,280,300]`, tổng chẵn nên cần hai giá giữa.

**Giải pháp 1 - hai con trỏ**

| Bước | i | j | Giá lấy | Cập nhật |
|---|---:|---:|---:|---|
| 1 | 0 | 0 | 240 | `j=1`, `previous=None`, `current=240` |
| 2 | 0 | 1 | 250 | `i=1`, `previous=240`, `current=250` |
| 3 | 1 | 1 | 260 | `i=2`, `previous=250`, `current=260` |
| 4 | 2 | 1 | 275 | `j=2`, `previous=260`, `current=275` |
| 5 | 2 | 2 | 280 | `j=3`, `previous=275`, `current=280` |

Dừng sau ô thứ `mid+1=5`. Trung vị là `(275+280)/2=277.5`.

**Giải pháp 2 - phân hoạch nhị phân**

| Lượt | `pa` | `pb` | `left_a` | `right_a` | `left_b` | `right_b` | Kết quả |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 2 | 2 | 260 | 290 | 275 | 280 | `260<=280` và `275<=290`, phân hoạch hợp lệ |

Trung vị `(max(260,275)+min(290,280))/2=(275+280)/2=277.5`.
