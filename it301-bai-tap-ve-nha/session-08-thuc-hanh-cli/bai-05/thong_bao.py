# Bản tham khảo có hỗ trợ AI.
"""Nghiệp vụ bảng thông báo đơn hàng của ứng dụng Tiki.

Thông báo mới nhất đứng đầu. Bảng thông báo là danh sách liên kết đơn có head và size. Không dùng list Python để lưu bảng.
Các hàm đo so sánh với list Python bằng timeit.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        """Thêm value trước head, tăng size."""
        self.head = Node(value, self.head)
        self.size += 1

    def get(self, index):
        """Giá trị ở chỉ số index (0 là head); ngoài 0..size-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if not 0 <= index < self.size:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value


def make_feed():
    """Có sẵn. Bảng mẫu: thêm lần lượt 5 thông báo, thông báo thêm sau cùng đứng đầu."""
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed, text):
    """Thêm thông báo mới (bỏ khoảng trắng hai đầu, 1 đến 60 ký tự, sai báo ValueError("Thông báo phải có từ 1 đến 60 ký tự")).
    Trả về nội dung đã thêm."""
    value = text.strip()
    if not 1 <= len(value) <= 60:
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(value)
    return value


def parse_count(text, low, high, message):
    """Có sẵn. Số nguyên trong [low, high], sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    """k thông báo mới nhất (k là số nguyên dương; k lớn hơn size thì lấy tất cả) dưới dạng list, duyệt một lần từ head.
    k sai báo ValueError("Số thông báo phải là số nguyên dương")."""
    error = "Số thông báo phải là số nguyên dương"
    k = parse_positive(k_text, error)
    result = []
    current = feed.head
    for _ in range(min(k, feed.size)):
        result.append(current.value)
        current = current.next
    return result


def notice_at(feed, i_text):
    """Thông báo thứ i (đếm từ 1, mới nhất là 1); ngoài 1..size báo ValueError("Thứ tự phải từ 1 đến <size>")."""
    error = f"Thứ tự phải từ 1 đến {feed.size}"
    i = parse_positive(i_text, error)
    if i > feed.size:
        raise ValueError(error)
    return feed.get(i - 1)


def bench_front(sizes, number=1):
    """Với từng n: thời gian (ms) thêm n thông báo vào đầu một list rỗng bằng insert(0, ...) và vào một NoticeFeed rỗng.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    for n in sizes:
        def prepend_list():
            items = []
            for i in range(n):
                items.insert(0, i)

        def prepend_feed():
            feed = NoticeFeed()
            for i in range(n):
                feed.add_first(i)

        rows.append((n, measure(prepend_list, number), measure(prepend_feed, number)))
    return rows


def bench_index(sizes, probes=200, number=1):
    """Với từng n: dựng list và NoticeFeed n phần tử (không tính giờ), rồi đo (ms) đọc probes vị trí rải đều 0..n-1
    bằng items[i] và bằng feed.get(i). Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    for n in sizes:
        items = list(range(n))
        feed = NoticeFeed()
        for i in range(n - 1, -1, -1):
            feed.add_first(i)
        indices = tuple(i * (n - 1) // max(1, probes - 1) for i in range(probes)) if n else ()

        def read_list():
            for i in indices:
                items[i]

        def read_feed():
            for i in indices:
                feed.get(i)

        rows.append((n, measure(read_list, number), measure(read_feed, number)))
    return rows


def parse_positive(text, error):
    try:
        text = text.strip()
        if not text.isdecimal():
            raise ValueError
        value = int(text)
        if value < 1:
            raise ValueError
    except ValueError:
        raise ValueError(error) from None
    return value


def measure(task, number):
    return timeit.timeit(task, number=number) * 1000 / number
