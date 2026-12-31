# Phân tích lỗi: công cụ thu nhỏ bộ dữ liệu sai

## 1. Chạy tay mã hiện tại

| k | data trước khi bỏ | smaller | fails(smaller) | data sau đó |
|---|---|---|---|---|
| 0 | [120, 85, 120, 60, 85, 300] | [85, 120, 60, 85, 300] | True | [85, 120, 60, 85, 300] |
| 1 | [85, 120, 60, 85, 300] | [85, 60, 85, 300] | True | [85, 60, 85, 300] |
| 2 | [85, 60, 85, 300] | [85, 60, 300] | False | [85, 60, 85, 300] |
| 3 | [85, 60, 85, 300] | [85, 60, 85] | False | [85, 60, 85, 300] |
| 4 | [85, 60, 85, 300] | [85, 60, 85] | False | [85, 60, 85, 300] |
| 5 | [85, 60, 85, 300] | [85, 60, 85, 300] | False | [85, 60, 85, 300] |

Các giá trị trên lấy đúng tại vị trí vòng lặp thứ nhất của mã hiện tại. Ở đây số phần tử thực tế không đủ để mã đã viết vòng `range(6)` tự đổi theo biến `data`; vẫn tiếp tục dùng các chỉ số cũ.

## 2. Phần tử bị bỏ sót

Sau khi giữ bản `[85, 120, 60, 85, 300]` ở `k = 0`, vị trí đầu tiên của phần tử `85` mới lùi vào vị trí mới. Cụ thể, mã không quay lại đầu vòng ngay: nó vẫn giữ `k = 1`, nên phần tử `120` ở vị trí cũ 1 được thử trước thay vì quay thử lại phần tử `85` ở vị trí mới 0. Trong `range` còn cũ, nhiều phần tử ở vị trí mới không được xem xét lần này; điều này trái với B2, phần tử đầu của mỗi lần bỏ thành công phải làm giải thuật quay lại B1 từ vị trí đầu.

## 3. Vì sao không báo lỗi chỉ số

Với vòng `for k in range(len(data ban đầu))`, `k = 4` và `k = 5` vẫn lấy chỉ số theo độ dài ban đầu 6. Sau khi `data` đã ngắn xuống còn 4 phần tử, Python vẫn không sinh lỗi vì phép cắt không nhất thiết truy cập chỉ số ngoài trong cách đặt lại: `data[:4] + data[5:]` cho `[85, 60, 85]` và `data[:5] + data[6:]` cho chính bản hiện `[85, 60, 85, 300]`. Cả hai đều không làm lộ lỗi nên không thay `data`.

## 4. Chạy tay giải thuật đúng

| Lượt | Bỏ phần tử nào | Bộ còn lại |
|---|---|---|
| Bắt đầu | Không bỏ | [120, 85, 120, 60, 85, 300] |
| 1 | 120 ở vị trí 0 | [85, 120, 60, 85, 300] |
| 1 - quay lại đầu | 85 ở vị trí 0 | [120, 60, 85, 300] |
| 1 - quay lại đầu | 120 ở vị trí 1 | [85, 60, 85, 300] |
| 2 | 85 ở vị trí 0 | [60, 85, 300] |
| 2 - quay lại đầu | 60 ở vị trí 0 | [85, 300] |
| 2 - quay lại đầu | 300 ở vị trí 1 | [85, 85] |

Có 4 lần bỏ thành công và giải thuật quay lại đầu sau mỗi lần; sau đó một lượt cuối không bỏ thêm phần tử nào được, kết thúc `[85, 85]`.

## 5. Bộ nhỏ nhất nói gì về lỗi của revenue_fast

`[85, 85]` cho thấy `revenue_fast` dùng `sum(set(amounts))`, chỉ cộng mỗi giá trị một lần. Khi bỏ bất kỳ một hóa đơn `85`, bộ còn lại không còn hai giá trị trùng nhau nên hai hàm cho cùng tổng; vì vậy đây là bộ nhỏ nhất. Ca `[0, 40, 0]` có hai hóa đơn trùng nhưng `0` không làm sai chênh lệch: `sum(set([0,40,0])) = 40`, còn tổng brute là `40`, nên không làm lộ lỗi.

## 6. Không sửa list của người gọi

`shrink` dùng `small = list(data)` rồi tạo các bản nhỏ bằng `small[:k] + small[k + 1:]`. Đây là phép ghép hai lát cắt mới nên `data` gốc không bị thay; khi tìm thấy bản lỗi, chỉ gán lại biến `small`, không gán lại `data`.

## 7. Số lần gọi fails

Thêm/thay một phần tử thành công và có thể quay lại từ đầu. Với `n` phần tử ban đầu, độ tăng gọi `fails` tối đa là khoảng `n(n+1)/2`, tức `O(n^2)`; thực hành viết đáp án là không quá khoảng `n(n+1)/2`, chứ không phải `n^2` gọi sau khi đã xác định phần tử.

## 8. Bộ dữ liệu thử

| Dữ liệu và điều kiện | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[70, 70]`, `fails` | `[70, 70]` | `[70, 70]` |
| `[]`, `fails` | Không làm lộ lỗi | `[]: bộ này không làm lộ lỗi` |
| `[9, 1, 1, 9]`, `sum(data) >= 10` | `[1, 9]` | `[1, 9]` |
| `[3, 3, 3, 3]`, `sum(data) >= 10` | `[3, 3, 3, 3]` | `[3, 3, 3, 3]` |
| `[1, 7, 2, 7, 3]`, `7 in data` | `[7]` | `[7]` |
