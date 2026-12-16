
### 1. Bối cảnh & Vấn đề



Bản đồ điều phối của Xanh SM chia mỗi thành phố thành các **khu vực** (mã như `HN-BD` cho Ba Đình, `HN-CG` cho Cầu Giấy). Mỗi giây, hệ thống cập nhật **số xe đang ở từng khu vực** để điều xe từ khu thừa sang khu thiếu. Một thành phố có vài trăm khu vực, và số xe của mỗi khu vực được cập nhật liên tục.


- `put(key, value)`: khóa đã có thì cập nhật giá trị (không tăng số khu vực); khóa mới thì thêm, rồi nếu hệ số tải **lớn hơn** 0,75 thì gấp đôi số ô và băm lại mọi cặp.
- `get(key, default=None)`: giá trị của khóa, không có thì trả `default`.
- `size()`: số khu vực khác nhau.



Tệp `bang_khu_vuc.py` trong thư mục khởi đầu:

```python
class ZoneTable:
    # Bảng băm chaining tự mở rộng: khóa là mã khu vực, giá trị là số xe đang ở khu vực.
    # Hệ số tải vượt 0,75 thì gấp đôi số ô và băm lại.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        h = 0
        for ch in key:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, key, value):
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
        else:
            bucket.append([key, value])
        self._size += 1
        if self._size / self._capacity > 0.75:
            self._resize()

    def get(self, key, default=None):
        for pair in self._buckets[self._index(key)]:
            if pair[0] == key:
                return pair[1]
        return None

    def size(self):
        return self._size

    def _resize(self):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(self._capacity * 2)]
        for bucket in old_buckets:
            for pair in bucket:
                self._buckets[self._index(pair[0])].append(pair)
        self._capacity *= 2


zones = ZoneTable()
for code, cars in [("HN-BD", 12), ("HN-CG", 8), ("HN-HK", 15)]:
    zones.put(code, cars)
print("Ba Đình:", zones.get("HN-BD"), "| Cầu Giấy:", zones.get("HN-CG"), "| số khu vực:", zones.size())
```


Ba test trong `test_bang_khu_vuc.py`: thêm hai khu vực rồi tra; thêm ba khu vực rồi đếm; tra khu vực không có. Kết quả `pytest -q`: `3 passed in 0.01s`. Chạy đoạn cuối tệp:

```plaintext
Ba Đình: 12 | Cầu Giấy: 8 | số khu vực: 3
```

Kết quả trông đúng. Nhiệm vụ của bạn là tìm ra những dữ liệu mà đoạn mã này **không** xử lý đúng.

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Cập nhật nhiều lần một khu vực:** số khu vực và số ô của bảng sau đó là bao nhiêu? Vòng `for ... else` của Python chạy nhánh `else` khi nào?

**Hướng 2 — Tra khu vực không có với `default` khác `None`.**

**Hướng 3 — Đủ nhiều khu vực để bảng mở rộng:** thêm 40 khu vực rồi tra lại tất cả. Đếm số khu vực tra sai.

**Hướng 4 — So với `dict` của Python:** chạy 2.000 thao tác ngẫu nhiên (`put` khóa cũ, khóa mới, `get`) trên cả hai; ghi thao tác đầu tiên hai bên khác nhau.

### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**


**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân, và bảng chạy tay (nội dung các ô, `_size`, `_capacity`) trên dữ liệu ngắn nhất làm lộ lỗi.
- Đề xuất **giải pháp thứ hai** không tự cài bảng băm. So sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O trung bình và xấu nhất), bộ nhớ phụ, thời gian đo với 100.000 lệnh `put`/`get`, độ dễ đọc và bảo trì, mức phù hợp với hệ thống điều phối. Nêu rõ bạn chọn giải pháp nào.

**(3) Sửa mã và cài giải pháp thứ hai (trong `bang_khu_vuc.py`)**

- Sửa `ZoneTable` để hết mọi lỗi bạn tìm được; không đổi tên lớp, phương thức, tham số.
- Viết thêm lớp `DictZoneTable` theo giải pháp thứ hai, cùng ba phương thức `put`, `get`, `size` và cùng hành vi.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1) trên cả hai lớp, ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-15 rồi chép các tệp vào kho: `bang_khu_vuc.py`, `test_bang_khu_vuc.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã và viết thêm lớp trong `bang_khu_vuc.py`.
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
