# Phân tích và thiết kế: số cách chọn hộp quà

Bản tham khảo có hỗ trợ AI.

## 1. Input / Output

Hai hàm đếm nhận hai số nguyên n và k, trả về số nguyên không âm. Chọn 0 ô hoặc chọn hết trả 1. k ngoài 0..n trả 0, kể cả khi n âm khiến không có k hợp lệ. Ví dụ (5, 2) trả 10 và (300, 150) trả số nguyên chính xác có 89 chữ số.

Hàm prize_message cũng nhận hai số nguyên nhưng chỉ chấp nhận bản đồ và lượt chọn dương. Nếu n hoặc k không dương thì trả “Dữ liệu trò chơi không hợp lệ.” Nếu k lớn hơn n thì trả “Không đủ ô: cần chọn k ô nhưng chỉ có n ô.”, thay các ký hiệu bằng số thật. Nếu hợp lệ thì báo số cách, chẳng hạn “Có 10 cách chọn 2 ô trong 5 ô.” Hai bản đồ lớn vẫn trả thông báo đầy đủ.

## 2. Giải pháp 1 — Đệ quy Pascal có ghi nhớ

Xét ô cuối. Chọn ô đó thì còn chọn k - 1 trong n - 1 ô. Bỏ ô đó thì còn chọn k trong n - 1 ô. Hai trường hợp rời nhau nên cộng lại. Bộ nhớ đệm lưu kết quả của từng cặp (n, k) để tránh tính lại.

Với 5 chọn 2, hai nhánh là 4 chọn 1 và 4 chọn 2, cho 4 + 6 = 10.

    Nếu k ngoài 0..n, trả 0
    Dùng tính đối xứng để đặt k = min(k, n - k)
    Gọi hàm đệ quy có bộ nhớ đệm
        Nếu k = 0 hoặc k = n, trả 1
        Cộng kết quả của (n - 1, k - 1) và (n - 1, k)

Cơ sở là không chọn hoặc chọn tất cả, mỗi trường hợp có một cách. Phần ghép là tổng của hai trường hợp. Mỗi bước giảm n đi một nên tiến về cơ sở. Lúc sâu nhất có tối đa n khung của hàm đệ quy với n dương, cộng một khung cố định của hàm gọi bên ngoài.

## 3. Giải pháp 2 — Tích từng bước

Đặt m = min(k, n - k). Bắt đầu từ số cách chọn 0 bằng 1. Ở bước i, nhân kết quả trước với n - m + i rồi chia nguyên cho i. Sau bước i, kết quả là số cách chọn i trong n - m + i ô, nên phép chia luôn hết. Không có lời gọi đệ quy.

    Nếu k ngoài 0..n, trả 0
    m = min(k, n - k)
    kết quả = 1
    Với i từ 1 đến m:
        kết quả = kết quả * (n - m + i) // i
    Trả kết quả

Với 5 chọn 2, m = 2. Bước 1 được 1 × 4 // 1 = 4. Bước 2 được 4 × 5 // 2 = 10.

## 4. Đo thời gian và số lời gọi

Python 3.14.5, Windows 64-bit, AMD Ryzen 5 5500U. Dùng timeit.repeat, 5 nhóm gồm 100 lượt cho mỗi cỡ. Lấy thời gian nhóm nhanh nhất chia 100. Mỗi lượt của giải pháp 1 xóa cache trước khi tính. Phép đo bao gồm chi phí xóa cache. Số lời gọi tính từ cache_info, gồm lần tính mới và lần lấy lại, không tính lớp bọc ngoài.

| n, k | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Lời gọi GP1 | GP2 |
|---|---|---|---|---|
| 16, 8 | 0,00004840 | 0,00000156 | 129 = 80 mới + 49 lấy lại | 8 vòng |
| 18, 9 | 0,00006301 | 0,00000168 | 163 = 99 mới + 64 lấy lại | 9 vòng |
| 20, 10 | 0,00007700 | 0,00000182 | 201 = 120 mới + 81 lấy lại | 10 vòng |
| 22, 11 | 0,00009504 | 0,00000272 | 243 = 143 mới + 100 lấy lại | 11 vòng |

## 5. So sánh

Gọi m = min(k, n - k). Big-O dưới đây đếm phép toán và số ô lưu. Chi phí thực tế của số nguyên lớn còn phụ thuộc số chữ số.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(nm) cho đầu vào không ở cơ sở khi cache rỗng | O(m) bước tính |
| Bộ nhớ phụ | O(nm) ô cache cho một lần tính và O(n) khung. Cache giữ lại qua các lần gọi. | O(1) biến, gồm số nguyên kết quả có kích thước tăng |
| Kết quả đo | 0,00009504 giây tại n = 22 | 0,00000272 giây tại n = 22 |
| Dễ đọc và bảo trì | Bám theo cách tách chọn hoặc bỏ ô cuối | Gọn nhưng cần hiểu vì sao phép chia từng bước luôn hết |
| Phù hợp bối cảnh | Hữu ích để minh họa và tái dùng bài toán con | Phù hợp bản đồ lớn, không phụ thuộc độ sâu đệ quy |

prize_message dùng giải pháp 2 vì các số đo đều thấp hơn, không giữ cache và không tăng call stack. Phép nhân và chia nguyên giữ kết quả chính xác. Bộ kiểm tra xác nhận các trường hợp 40 chọn 20 và 300 chọn 150 đáp ứng giới hạn 2 giây.

## 6. Chạy tay với 5 chọn 2

GP1 theo thứ tự trái trước. Dấu * là lấy lại từ cache.

    (5,2) = 10
      (4,1) = 4
        (3,0) = 1
        (3,1) = 3
          (2,0) = 1
          (2,1) = 2
            (1,0) = 1
            (1,1) = 1
      (4,2) = 6
        (3,1)* = 3
        (3,2) = 3
          (2,1)* = 2
          (2,2) = 1

Có 13 lời gọi, gồm 11 lần tính mới và 2 lần lấy lại. Nhánh sâu nhất có 5 khung.

| Bước GP2 | Tính | Kết quả |
|---|---|---|
| Khởi tạo | Chọn 0 | 1 |
| i = 1 | 1 × 4 // 1 | 4 |
| i = 2 | 4 × 5 // 2 | 10 |

GP2 tính hai giá trị mới. Mỗi bước dùng kết quả bước trước đúng một lần.
