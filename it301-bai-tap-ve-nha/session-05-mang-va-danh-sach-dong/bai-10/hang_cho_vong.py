# Ban tham khao co ho tro AI.
"""Hàng chờ đơn GrabFood tại bếp trung tâm, cố định số chỗ."""


class KitchenQueue:
    """Hàng chờ đơn có tối đa capacity đơn; đơn vào trước được nấu trước."""

    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._data = [None] * capacity        # vùng lưu trữ cố định, không thêm bớt ô

        self._head = 0
        self._count = 0

    def size(self):
        """Số đơn đang chờ."""
        return self._count

    def is_full(self):
        """True nếu đã đủ capacity đơn."""
        return self._count == len(self._data)

    def enqueue(self, code):
        """Thêm đơn vào cuối hàng; trả True, hoặc False nếu hàng đã đầy."""
        if self.is_full():
            return False
        tail = (self._head + self._count) % len(self._data)
        self._data[tail] = code
        self._count += 1
        return True

    def dequeue(self):
        """Lấy và xóa đơn đứng đầu; hàng rỗng trả None. O(1), không dịch phần tử."""
        if self._count == 0:
            return None
        code = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._count -= 1
        return code

    def peek(self):
        """Đơn đứng đầu mà không xóa; rỗng trả None."""
        return self._data[self._head] if self._count else None

    def to_list(self):
        """List các đơn từ đầu hàng tới cuối hàng."""
        capacity = len(self._data)
        return [self._data[(self._head + i) % capacity] for i in range(self._count)]


if __name__ == "__main__":
    q = KitchenQueue(3)
    print("Thêm 4 đơn:", [q.enqueue(c) for c in ("GF1", "GF2", "GF3", "GF4")])
    print("Nấu:", q.dequeue(), "| đầu hàng:", q.peek(), "| hàng:", q.to_list())
    print("Thêm GF5:", q.enqueue("GF5"), "| hàng:", q.to_list(), "| đầy:", q.is_full())
    print("Nấu hết:", [q.dequeue() for _ in range(4)], "| còn:", q.size())
    big = KitchenQueue(50)
    served = 0
    for k in range(200000):
        big.enqueue(f"GF{k}")
        if big.size() > 40:
            big.dequeue()
            served += 1
    print("200.000 đơn, đã nấu:", served, "| đang chờ:", big.size(), "| đầu hàng:", big.peek())
