
### 1. Bối cảnh & Vấn đề



Tài xế **giao ghép** GrabFood nhận nhiều đơn trong một chuyến. Ứng dụng tài xế chạy bản Python rút gọn nên danh sách đơn được lưu bằng lớp `OrderArray`, một mảng động tự cài theo Lesson 04. Các phương thức `append`, `pop(index)`, `_resize`, `items` đã có, đã được kiểm tra kỹ và đúng.

Nhóm cần thêm ba phương thức:

- `extend(values)`: nhận cả lô đơn từ nhà hàng, thêm vào cuối (một lô có thể tới vài chục đơn).
- `index_of(value)`: vị trí đơn đầu tiên có mã đó; **không có thì báo `ValueError`** (giống `list.index`).
- `remove_all(value)`: khách hủy thì xóa **mọi** đơn có mã đó (do lỗi đồng bộ, một mã có thể bị ghi nhiều lần, kể cả liền nhau); trả về số đơn đã xóa.




```python
    def extend(self, values):
        # Thêm mọi phần tử của values vào cuối.
        if self._size + len(values) > self._capacity:
            self._resize(2 * self._capacity)
        for value in values:
            self._data[self._size] = value
            self._size += 1

    def index_of(self, value):
        # Chỉ số của lần xuất hiện đầu tiên; không có thì báo ValueError.
        for j in range(self._size):
            if self._data[j] == value:
                return j
        return -1

    def remove_all(self, value):
        # Xóa mọi lần xuất hiện của value, trả về số phần tử đã xóa.
        removed = 0
        j = 0
        while j < self._size:
            if self._data[j] == value:
                self.pop(j)
                removed += 1
            j += 1
        return removed
```


Ba test trong `test_don_ghep.py`: thêm lô 2 đơn vào mảng rỗng, tìm vị trí một mã có trong mảng, xóa một mã xuất hiện hai lần không liền nhau. Chạy đoạn cuối tệp:

```plaintext
Đơn đang giao: ['GF01', 'GF02', 'GF03']
Vị trí GF02: 1
Xóa GF02: 2 | còn: ['GF01', 'GF03']
```

Kết quả trông đúng. Nhiệm vụ của bạn là tìm ra những dữ liệu mà đoạn mã này **không** xử lý đúng.

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Lô đơn lớn:** thêm lô 10 đơn vào mảng đang có 1 đơn.

**Hướng 2 — Mã không có:** tìm vị trí một mã không có trong mảng. Theo đặc tả phải xảy ra điều gì?

**Hướng 3 — Mã trùng liền nhau:** xóa mã xuất hiện nhiều lần **liền nhau**, kể cả ở cuối mảng.

**Hướng 4 — Dữ liệu lớn:** mảng 40.000 đơn, một nửa là mã cần xóa. Đo thời gian `remove_all`. Lời giải thích "duyệt một lượt nên O(n)" có đúng không? Mỗi lần gọi `pop(j)` phải làm gì?

### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**

- Ghi vào bảng trong `PHAN_TICH.md`. Các bộ dữ liệu phải làm lộ **ít nhất 3 lỗi khác nhau**.

**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân, và bảng chạy tay (`_size`, `_capacity`, `_data`, chỉ số j) trên bộ dữ liệu nhỏ nhất làm lộ lỗi đó.
- Đếm số tham chiếu phải dịch của `remove_all` khi xóa m đơn trong mảng n đơn; kết luận Big-O thật. Ghi thời gian đo với 40.000 đơn.
- Đề xuất **giải pháp thứ hai** cho việc xóa mọi đơn trùng mã, chỉ duyệt mảng một lượt. So sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), thời gian đo, độ dễ đọc, mức phù hợp với chuyến 5 đơn và với bộ dữ liệu 200.000 đơn của máy chủ. Nêu rõ bạn chọn giải pháp nào.

**(3) Sửa mã và cài giải pháp thứ hai (trong `don_ghep.py`)**

- Viết thêm `remove_all_fast(value)`: cùng kết quả với `remove_all`, một lượt duyệt, không gọi `pop`; ô thừa ở đuôi đặt về `None`.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1), ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session05_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-05-mang-va-danh-sach-dong/bai-15 rồi chép các tệp vào kho: `don_ghep.py`, `test_don_ghep.py`, `PHAN_TICH.md`.
3. Điền `PHAN_TICH.md`, sửa và viết mã trong `don_ghep.py`.
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
