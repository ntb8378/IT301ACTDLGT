# Công thức khuyến mãi Haravan
Menu xem công thức và giá của các sản phẩm. Đổi công thức chuẩn hóa khoảng trắng rồi thử trên mọi sản phẩm trước khi lưu. Nếu biểu thức lỗi hoặc có sản phẩm bị âm, giữ công thức cũ. Thử công thức nhận lựa chọn cách tính, công thức và giá gốc nguyên không âm. Menu đo in thời gian, thoát kết thúc vòng lặp. Sai dữ liệu báo lỗi và quay về menu. Hai cách tính dùng phép chia nguyên, kiểm tra đủ hai số mỗi lần gặp toán tử và chỉ chấp nhận một kết quả cuối. Ký hiệu lạ bị từ chối khi tách dữ liệu. Trong các phép tính, lỗi được phát hiện theo thứ tự trái sang phải.

Cách 1 tách phần, tìm toán tử đầu tiên, tính hai số ngay trước nó theo đúng thứ tự, rồi thay ba phần bằng một kết quả. Lặp từ đầu chuỗi đến khi còn một số. Nếu không còn toán tử mà vẫn còn nhiều số, báo lỗi.

Cách 2 tách phần rồi duyệt một lần. Gặp số thì đẩy lên stack. Gặp toán tử thì lấy số bên phải trước, số bên trái sau, tính và đẩy kết quả về stack. Nếu thiếu số hoặc cuối cùng còn thừa số thì báo lỗi.

    gia = 1000
    Cách 1 sau mỗi lần rút gọn:
    1003 2 * 1 - 4 / → 2006 1 - 4 / → 2005 4 / → 501
    Cách 2 sau từng phần:
    [1000] → [1000,3] → [1003] → [1003,2] → [2006]
    → [2006,1] → [2005] → [2005,4] → [501]

Với n phần, cách 1 có thể dò lại và dời O(n) phần mỗi lần rút gọn, tổng O(n²) xấu nhất. Cách 2 xét n phần, dùng số lần push và pop tỷ lệ với n, nên O(n) nếu coi phép tính số nguyên có chi phí cố định. Cả hai dùng O(n) bộ nhớ cho phần đã tách và cách 2 có thể giữ O(n) toán hạng trong stack.

    Số toán tử   Cách 1 (ms)   Cách 2 (ms)
    1000              1.070         0.675
    2000              2.327         1.291
    4000              7.480         2.902

Số đo timeit trên Python 3.14.5, một lần mỗi phép đo. Cách 1 dễ theo dõi khi chạy tay trên công thức ngắn, nhưng phải quản lý vị trí trong list khi sửa. Cách 2 dễ bảo trì theo hai nhánh số và toán tử, cần nhớ thứ tự toán hạng khi pop. Chọn cách 2 cho công thức dài do tăng tuyến tính, có tốc độ đo tốt hơn và đạt ca 200.001 phần trong một giây. Bộ kiểm tra đạt 7/7.
