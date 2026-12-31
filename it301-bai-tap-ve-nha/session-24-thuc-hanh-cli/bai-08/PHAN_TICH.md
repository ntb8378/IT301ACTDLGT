# Phân tích và thiết kế: thời lượng xem phổ biến nhất VieON

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượt xem | Không nhập | `Số phút đã xem: ...`, cuối dòng `Có <n> lượt xem` | Không có |
| 2. Chọn giải pháp | Chuỗi `1`, `2`, `3` | `Đang dùng <tên>` | `Lỗi: Giải pháp phải là 1, 2 hoặc 3` |
| 3. Tìm phổ biến | Không nhập | `<m> phút, <c> lượt (<tên>)` hoặc `Chưa có lượt xem nào` | Không có |
| 4. Thêm lượt xem | Số nguyên 1..45 | `Đã thêm lượt xem thứ <k>: <m> phút` | `Lỗi: Số phút phải là số nguyên từ 1 đến 45` |
| 5. Kiểm chứng | Hạt giống 0..9999, số bộ 1..5000 | Dòng đạt mọi tính chất hoặc vi phạm ở bộ đầu tiên | Hai thông báo lỗi hạt giống/số bộ |
| 6. Đo | Không nhập | Ba dòng `n=...` cho n 500, 1000, 2000 | Không có |
| 7. Thoát | Không nhập | `Tạm biệt!` | Lựa chọn khác in lỗi menu |

## 2. Luồng chương trình

Mã giả:

```text
minutes = make_minutes()
solution = mode_v2
lặp:
    in menu
    đọc lựa_chọn
    nếu 1: in toàn bộ minutes
    nếu 2: chọn 1/2/bản nháp bằng choose; lưu tên
    nếu 3: gọi solution(minutes); in kết quả hoặc danh sách rỗng
    nếu 4: parse số phút; thêm vào minutes
    nếu 5: đọc hạt giống và số bộ; property_check; in đạt hoặc lỗi tính chất
    nếu 6: chạy benchmark và in số ms
    nếu 7: in "Tạm biệt!" rồi kết thúc
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 - vét cạn:** với mỗi giá trị trong danh sách, đếm lại số lần xuất hiện bằng vòng lặp. Cập nhật khi số lượt lớn hơn hoặc bằng và giá trị nhỏ hơn. Dữ liệu mẫu: 12 có 3 lượt, 45 có 3 lượt, kết quả là 12.
- **Giải pháp 2 - từ điển:** duyệt một lượt để đếm từng mức, sau đó duyệt từ điển theo quy tắc số lượt lớn nhất và mức nhỏ nhất.

```text
vét_cạn(minutes):
    nếu rỗng: trả None
    tốt nhất = None
    số_tốt_nhất = 0
    với từng value:
        count = số phần tử bằng value
        nếu count lớn hơn số_tốt_nhất hoặc
           count bằng và value nhỏ hơn tốt nhất:
            cập nhật
    trả tốt nhất

theo_từ_điển(minutes):
    counts = {}
    đếm mỗi value một lần
    chọn key có count lớn nhất; nếu hòa chọn key nhỏ nhất
```

## 4. Bốn tính chất và lời giải sai bị bắt

| Tính chất | Lời giải sai bị bắt | Bộ dữ liệu làm lộ |
|---|---|---|
| `rỗng phải trả None` | Trả `0` thay cho `None` khi danh sách rỗng | `[] -> 0` |
| `không có trong dữ liệu` | Trả mức ngoài dữ liệu, ví dụ `0` | `[5, 5, 9] -> 0` |
| `chưa phải nhiều nhất` | Luôn trả mức đầu tiên dù có mức cao hơn | `[2, 4, 1, 1, 1] -> 2` |
| `chưa phải nhỏ nhất trong các mức hòa` | Trả mức xuất hiện đầu tiên thay vì mức nhỏ nhất | `[1, 2, 3] -> 2 hoặc 3` |

## 5. Kiểm chứng bản nháp

| Hạt giống | Số bộ | Kết quả | Nguyên nhân |
|---|---|---|---|
| 7 | 300 | Vi phạm 46/300; bộ đầu `[1, 2, 3]` | Bản nháp dùng `>=`, giữ giá trị gặp sau cùng trong từ điển thay vì mức nhỏ nhất |
| 8 | 300 | Vi phạm 43/300; bộ đầu `[1, 1, 4, 4]` | Cùng sai: ưu tiên số lần nhưng hòa được giữ theo thứ tự gặp |

Hai hạt giống tái lập cùng kết quả. `property_check` luôn truyền một bản sao của mỗi bộ nên hàm thay đổi dữ liệu không làm biến đổi bộ gốc.

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | `O(n^2)`; n=500: 5.558 ms, n=1000: 21.648 ms, n=2000: 84.610 ms | `O(n)`; n=500: 0.037 ms, n=1000: 0.109 ms, n=2000: 0.132 ms |
| Bộ nhớ phụ | `O(1)` | `O(k)` cho k mức khác nhau |
| Độ dễ đọc | Trực tiếp, dễ hiểu theo cặp đếm/tìm | Rõ ràng, cần hiểu từ điển |
| Dễ bảo trì | Vòng lặp lồng nhau dễ sai ở nhiều mức, số lượng lớn | Tách đếm và chọn kết quả, ít vòng lặp |
| Phù hợp bối cảnh | Chỉ phù hợp danh sách rất nhỏ | Phù hợp dữ liệu lớn, nhiều lượt xem |

Phiên bản Python, máy đo: Python 3.14 trên Windows (kết quả chức năng 6). Khi n gấp đôi, giải pháp 1 tăng khoảng 3.9 lần và 3.9 lần; giải pháp 2 có dao động do bộ đếm quá nhỏ nên tỉ lệ không ổn định ở ba kích thước này, nhưng Big-O vẫn là tuyến tính.

## 7. Lựa chọn

Chọn **giải pháp 2** cho bối cảnh VieON: 400.000 lượt xem vẫn xử lý trong giới hạn kiểm tra, bộ nhớ O(k) chấp nhận được và kết quả có cùng quy tắc mức nhỏ nhất khi hòa.
