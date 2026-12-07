# Hàng chờ phát nhạc Zing MP3
## Đầu vào và đầu ra

- `add_song(code, title)` nhận hai chuỗi, bỏ khoảng trắng ở hai đầu và đổi mã sang chữ hoa. Trả `Đã thêm: MÃ - TÊN` khi thêm thành công. Nếu mã đã có, trả `Bài MÃ đã có trong hàng chờ.` và giữ nguyên hàng.
- `play_next()` lấy bài đầu theo thứ tự vào hàng và trả `Đang phát: MÃ - TÊN`. Nếu rỗng, trả `Hàng chờ đang trống, không có bài để phát.`. Khi lấy bài cuối cùng, cả head và tail về None.
- `remove_song(code)` nhận mã chuỗi, chuẩn hóa như lúc thêm. Nếu tìm thấy, trả `Đã bỏ: MÃ - TÊN`. Nếu không thấy, trả `Không tìm thấy bài MÃ trong hàng chờ.`. Xóa bài cuối thì bài trước nó trở thành tail, nên bài mới được nối đúng chỗ.
- `to_lines()` không cần tham số, trả list các dòng có số thứ tự từ 1. Hàng trống trả `["Hàng chờ đang trống."]`.

## Nối lại khi xóa

Bắt đầu từ `head → A → B → C → None`, với tail ở C. Khi duyệt, giữ `current` và `previous`.

    Bỏ A: head → B → C → None      tail giữ C
    Bỏ B: head → A → C → None      A.next đổi thành C
    Bỏ C: head → A → B → None      B.next = None, tail đổi thành B

Nếu xóa nút duy nhất thì previous và current.next đều là None, nên cả head lẫn tail đều về None.

## Các bước và độ phức tạp

Thêm bài: chuẩn hóa đầu vào, duyệt kiểm tra mã trùng, tạo nút nếu mã mới. Nếu hàng rỗng, gán head bằng nút mới. Nếu đã có bài, nối tail.next. Sau đó cập nhật tail và tăng size. Tốn O(n) trong trường hợp xấu nhất vì kiểm tra trùng, riêng bước nối cuối tốn O(1).

Bỏ bài: chuẩn hóa mã, duyệt với hai biến current và previous. Khi trùng, nối previous tới nút kế hoặc thay head nếu xóa đầu. Nếu current là tail, gán tail bằng previous. Giảm size và trả thông báo. Nếu duyệt hết thì trả thông báo không tìm thấy. Tốn O(n) do bước tìm.

Phát bài tốn O(1) vì truy cập ngay head. Hiển thị tốn O(n) vì duyệt mỗi nút một lần và tạo n dòng.
