# Ban tham khao co ho tro AI.
"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    # Mô phỏng từng lượt, mỗi lượt dịch n - 1 ô.
    result = drivers.copy()
    if result:
        for _ in range(k % len(result)):
            result.append(result.pop(0))
    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    # Tính vị trí ghi mỗi người đúng một lần, O(n).
    n = len(drivers)
    if not n:
        return []
    shift = k % n
    return [drivers[(shift + i) % n] for i in range(n)]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    # Xoay hàng bằng phương pháp O(n) rồi đọc tối đa ba tên.
    order = rotate_v2(drivers, k)
    if not order:
        return "Chưa có tài xế nào trong hàng."
    following = ", ".join(order[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {order[0]}, tiếp theo: {following}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
