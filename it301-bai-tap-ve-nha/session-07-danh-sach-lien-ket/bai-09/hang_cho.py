# Bản tham khảo có hỗ trợ AI.
"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                return f"Bài {code} đã có trong hàng chờ."
            current = current.next
        node = Node(f"{code} - {title}")
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1
        return f"Đã thêm: {node.value}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        return f"Đang phát: {value}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()
        previous = None
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                # Khi xoa nut dau, head thay vai tro cua lien ket truoc.
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                # Nut truoc tro thanh duoi, hoac None neu hang vua rong.
                if current is self.tail:
                    self.tail = previous
                self.size -= 1
                return f"Đã bỏ: {current.value}"
            previous, current = current, current.next
        return f"Không tìm thấy bài {code} trong hàng chờ."

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]
        lines = []
        current = self.head
        while current is not None:
            lines.append(f"{len(lines) + 1}. {current.value}")
            current = current.next
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
