# Phân tích và thiết kế: thẻ thành viên Highlands
## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả và trường hợp biên |
|---|---|---|
| Xem lịch sử | Chọn 1 | In từng hóa đơn theo thứ tự, tổng điểm và hạng. Nếu rỗng, in Chưa có hóa đơn nào. |
| Thêm hóa đơn | Số tiền nguyên từ 1.000 đến 5.000.000 đồng | Thêm vào cuối rồi in số tiền và điểm mới. Nếu sai, báo Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000. |
| Đếm hóa đơn lớn | Ngưỡng nguyên dương | In số hóa đơn có giá trị bằng hoặc trên ngưỡng. Lịch sử rỗng cho 0. Ngưỡng sai báo Lỗi: Ngưỡng phải là số nguyên dương. |
| Hóa đơn lớn nhất | Chọn 4 | In giá trị lớn nhất, hoặc Chưa có hóa đơn nào. |
| Thoát | Chọn 5 | In Cảm ơn quý khách. Hẹn gặp lại! |
| Mục sai | Lựa chọn ngoài 1–5 | In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Hóa đơn dưới 10.000 đồng được 0 điểm, đúng 10.000 đồng được 1 điểm. Với một hóa đơn, hàm lớn nhất trả chính giá trị đó.

## 2. Luồng chương trình

Nạp bản sao lịch sử mẫu rồi hiện menu. Đọc lựa chọn và gọi thao tác tương ứng. Kiểm tra dữ liệu trước khi thay đổi lịch sử. Sau mỗi thao tác hoặc lỗi nhập, trở về menu. Mục 5 kết thúc.

## 3. Ba hàm đệ quy

| Hàm | Cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | Rỗng trả 0 | Cộng điểm phần tử đầu với tổng điểm phần sau | Bỏ một hóa đơn mỗi lần |
| count_big | Rỗng trả 0 | Cộng 1 nếu phần tử đầu đạt ngưỡng, rồi cộng kết quả phần sau | Bỏ một hóa đơn mỗi lần |
| largest | Rỗng trả None | So hóa đơn đầu với kết quả phần sau. Nếu phần sau rỗng thì lấy hóa đơn đầu. | Bỏ một hóa đơn mỗi lần |

    total_points([45000, 120000, 59000])
      total_points([120000, 59000])
        total_points([59000])
          total_points([]) -> 0
        -> 5 + 0 = 5
      -> 12 + 5 = 17
    -> 4 + 17 = 21

## 4. Hội viên có 5.000 hóa đơn

Cả ba hàm có thể cần 5.001 khung, tính cả danh sách rỗng. Trên Python với giới hạn độ sâu thông thường, chúng có thể báo RecursionError trước khi đến cơ sở. Hơn nữa, các lát cắt tạo danh sách mới với tổng n(n−1)/2 phần tử được sao chép. Truyền chỉ số có thể tránh sao chép, còn vòng lặp là lựa chọn cho dữ liệu lớn khi không có ràng buộc đệ quy.
