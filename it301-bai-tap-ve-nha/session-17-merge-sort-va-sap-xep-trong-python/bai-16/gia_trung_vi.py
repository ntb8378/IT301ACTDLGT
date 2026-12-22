"""Giá trung vị của tuyến từ hai kênh bán vé FUTA: hai giải pháp."""


def median_v1(a, b):
    """Trung vị của mọi giá trong hai list đã xếp tăng dần a, b (tổng số giá >= 1); không sửa a, b."""
    # Hai con trỏ đi đến giữa hai list đã xếp: O(n + m) thời gian, O(1) nhớ.
    total = len(a) + len(b)
    midpoint = total // 2
    i = j = 0
    previous = current = None

    for position in range(midpoint + 1):
        previous = current
        if j >= len(b) or (i < len(a) and a[i] <= b[j]):
            current = a[i]
            i += 1
        else:
            current = b[j]
            j += 1

    if total % 2 == 1:
        return current
    return (previous + current) / 2


def median_v2(a, b):
    """Như median_v1 nhưng làm theo cách khác."""
    # Phân hoạch nhị phân: O(log(min(n, m))) thời gian, O(1) nhớ.
    if len(a) > len(b):
        a, b = b, a
    if not a:
        if not b:
            raise ValueError("Hai list đều rỗng")
        combined_length = len(b)
        middle = combined_length // 2
        if combined_length % 2 == 1:
            return b[middle]
        return (b[middle - 1] + b[middle]) / 2

    total = len(a) + len(b)
    left = 0
    right = len(a)
    while left <= right:
        partition_a = (left + right) // 2
        partition_b = (total + 1) // 2 - partition_a

        left_a = a[partition_a - 1] if partition_a > 0 else float("-inf")
        right_a = a[partition_a] if partition_a < len(a) else float("inf")
        left_b = b[partition_b - 1] if partition_b > 0 else float("-inf")
        right_b = b[partition_b] if partition_b < len(b) else float("inf")

        if left_a <= right_b and left_b <= right_a:
            if total % 2 == 1:
                return max(left_a, left_b)
            return (max(left_a, left_b) + min(right_a, right_b)) / 2
        if left_a > right_b:
            right = partition_a - 1
        else:
            left = partition_a + 1

    raise ValueError("Hai list không hợp lệ")


def median_line(a, b):
    """Dòng hiển thị giá trung vị, dùng giải pháp đã chọn."""
    if not a and not b:
        return "Không có dữ liệu giá"

    median = median_v2(a, b)
    if median == int(median):
        return f"Giá trung vị: {int(median)} nghìn"
    return f"Giá trung vị: {median:.1f} nghìn"


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    app = [250, 260, 290, 310]
    agency = [240, 275, 280]
    print(median_v1(app, agency), median_v2(app, agency), "|", median_line(app, agency))
    print(median_line(app, agency + [300]))
    print(median_line([], [270]), "|", median_line([], []))
    print("Dữ liệu gốc:", app, agency)
