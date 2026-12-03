# Phân tích xoay vòng lượt ưu tiên

Bản tham khảo có hỗ trợ AI.

## 1. Input / Output

| Hàm | Đầu vào | Kết quả thường | Các bẫy |
|---|---|---|---|
| `rotate_v1`, `rotate_v2` | List tài xế và số nguyên k | List mới sau khi xoay trái k lượt | Rỗng trả []; k bằng bội của n hoặc hàng một người trả bản sao giữ nguyên thứ tự; k lớn lấy dư; k âm xoay phải |
| `next_round_message` | List tên dạng chuỗi và số nguyên k | Thông báo người ưu tiên và tối đa hai người tiếp theo | Rỗng báo chưa có tài xế; một người để trống phần tiếp theo; dòng thông báo giữ nguyên k người dùng nhập |

Ví dụ hàng An, Bình, Chi, Dũng, Em với k = 2 cho Chi, Dũng, Em, An, Bình. Các hàm giữ nguyên danh sách gốc.

## 2. Giải pháp 1

Sao chép hàng, rồi mô phỏng từng lượt bằng cách lấy người đầu và đưa xuống cuối. Dùng phần dư để bỏ các vòng đầy đủ. Ví dụ sau lượt 1 Bình lên đầu, sau lượt 2 Chi lên đầu.

```text
hàng ← bản sao đầu vào
nếu hàng rỗng thì trả hàng
lặp k % n lượt:
    lấy người đầu hàng
    đưa người đó xuống cuối hàng
trả hàng
```

## 3. Giải pháp 2

Tính vị trí đầu mới bằng `k % n`. Đọc từ vị trí đó và dùng phép chia dư để quay về đầu danh sách khi đi qua ô cuối. Với k = 2, đọc các ô 2, 3, 4, 0, 1.

```text
nếu n = 0 thì trả danh sách rỗng mới
đầu ← k % n
với i từ 0 đến n - 1:
    ghi đầu vào[(đầu + i) % n] vào ô i của kết quả
trả kết quả
```

## 4. Đo thời gian và số thao tác

Python 3.14.5, Windows 11 AMD64. Dữ liệu được tạo ngoài đoạn đo. Dùng `timeit.repeat` với `number=1`, `repeat=3` và lấy lần nhanh nhất, k = n − 1. Đếm theo vòng lặp, mỗi lượt GP1 cộng n − 1 vào số tham chiếu bị dời bởi `pop(0)`; mỗi lần đọc của GP2 cộng 1 vào số phép cộng chỉ số. Hai cột đếm hai loại thao tác khác nhau.

| n | GP1 (giây) | GP2 (giây) | GP1 số tham chiếu bị dời | GP2 số phép cộng chỉ số |
|---:|---:|---:|---:|---:|
| 10000 | 0.011701 | 0.000605 | 99980001 | 10000 |
| 20000 | 0.047743 | 0.001356 | 399960001 | 20000 |
| 40000 | 0.184609 | 0.002605 | 1599920001 | 40000 |

## 5. So sánh

| Tiêu chí | GP1 | GP2 |
|---|---|---|
| Thời gian | O(n + rn) với r = k % n; xấu nhất O(n²) | O(n) |
| Bộ nhớ | O(n) tính cả list trả về, O(1) ngoài list đó | O(n) tính cả list trả về, O(1) ngoài list đó |
| Đo ở n = 40000 | 0.184609 giây | 0.002605 giây |
| Dễ đọc và bảo trì | Bám sát thao tác lấy đầu, đưa xuống cuối | Cần hiểu phép chia dư; mỗi ô được đọc một lần |
| Phù hợp bối cảnh | Dùng để đối chiếu hàng nhỏ | Phù hợp hàng lớn |

Chọn GP2 cho thông báo vì ở 40.000 tài xế thời gian đo thấp hơn khoảng 71 lần. Test thông báo cho 100.000 tài xế và 99.999 lượt chạy đạt giới hạn một giây.

## 6. Chạy tay với k = 7

Vì `7 % 5 = 2`, vòng đầu 5 lượt đưa hàng về thứ tự ban đầu và được bỏ qua.

| Bước | GP1 | GP2 |
|---|---|---|
| 0 | An, Bình, Chi, Dũng, Em | Đầu mới ở ô 2 |
| 1 | Bình, Chi, Dũng, Em, An | Chi vào ô 0 |
| 2 | Chi, Dũng, Em, An, Bình | Dũng vào ô 1 |
| 3 | Hoàn tất | Em vào ô 2 |
| 4 | | An vào ô 3 |
| 5 | | Bình vào ô 4 |

GP1 dời 4 tham chiếu mỗi lượt, tổng 8. GP2 dời 0 tham chiếu trong danh sách gốc và ghi 5 tham chiếu vào danh sách mới.
