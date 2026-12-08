# Gộp hàng chờ Co.opmart
## Luồng và dữ liệu

Menu tạo hai quầy mẫu rồi nhận lựa chọn cho tới khi thoát. Xem quầy in mã khách theo thứ tự, hoặc None khi trống. Khách vào nhập quầy 1 hoặc 2, nhận số tiếp theo và nút được nối cuối quầy. Phục vụ lấy số đầu và trả về số đó, quầy trống báo lỗi. Khi đóng quầy 2, chọn một trong hai cách chuyển nút. Kết quả là số khách được chuyển; nếu quầy 2 rỗng thì trả 0. Sau khi gộp, quầy 2 rỗng và vẫn nhận khách mới. Chức năng đo in ms cho mỗi cặp quầy, quầy hoặc lựa chọn sai thì báo lỗi rồi trở về menu.

## Hai cách gộp

Cách 1 lấy từng nút ở head quầy 2, dò lại từ head quầy 1 để tìm vị trí, rồi nối nút đó vào đúng chỗ. Nếu chưa có nút trước thì cập nhật head; nếu không còn nút sau thì cập nhật tail. Khi hoàn tất, xóa tham chiếu tail của quầy 2.

Cách 2 giữ previous và current giữa các lần chuyển. Dời current tới nút đầu tiên có giá trị lớn hơn khách cần chèn, nối previous hoặc head vào nút mới chuyển, rồi cho nút đó trỏ vào current. Đặt previous lên nút vừa chuyển để tiếp tục xử lý. Khi current là None thì mỗi nút còn lại được nối vào cuối và trở thành tail. Cả hai tái sử dụng đúng các nút cũ.

    Trước: A = 101 → 104 → 105 → 109; B = 103 → 106 → 107 → 108 → 110
    Chèn 103: 101.next → 103; 103.next → 104
    Chèn 106: 105.next → 106; 106.next → 109
    Chèn 107, 108: lần lượt nối sau 106, 107 và trước 109
    Chèn 110: 109.next → 110; tail A = 110
    Sau: A = 101 → 103 → 104 → 105 → 106 → 107 → 108 → 109 → 110
         B có head = tail = None

Cách 1 quay về 101 ở mỗi lượt. Cách 2 sau khi chèn 103 giữ mốc trước là 103 và nút đang xét là 104. Với n khách quầy 1, m khách quầy 2, cách 1 có thể phải đi qua mn + m(m−1)/2 nút khi toàn bộ khách quầy 2 xếp sau khách quầy 1. Cách 2 chỉ đi qua tối đa n nút ban đầu của quầy 1 và xử lý đúng m nút chuyển.

## So sánh

Python 3.14.5, trung bình 3 lần đo bằng timeit. Mỗi lần dùng cặp quầy mới, thời gian dựng hàng nằm ngoài phần đo.

    Khách/quầy   Cách 1 (ms)   Cách 2 (ms)
    500              10.439         0.080
    1000             42.321         0.155
    2000            163.502         0.311

- Tốc độ. Cách 1 O(m(n+m)), cách 2 O(n+m). Khi gấp đôi hai hàng, số đo của cách 1 tăng khoảng 4×, cách 2 khoảng 2×.
- Bộ nhớ phụ. Cả hai dùng O(1) ngoài các nút sẵn có.
- Dễ đọc. Cách 1 coi mỗi khách là một lần chèn độc lập. Cách 2 cần hiểu vì sao mốc duyệt chỉ đi tới.
- Dễ bảo trì. Cả hai cần kiểm tra các ca chèn đầu, nối cuối và quầy rỗng. Cách 2 còn cần giữ đúng vị trí previous sau mỗi lần chuyển.
- Phù hợp bối cảnh. Chọn cách 2 cho giờ đông vì chỉ duyệt tiến. Khi hai quầy có 100.000 khách mỗi quầy, cách 2 đạt giới hạn một giây trong bộ kiểm tra.

Bộ kiểm tra gốc đạt 7/7, gồm kiểm tra danh tính nút và 200 cặp hàng ngẫu nhiên.
