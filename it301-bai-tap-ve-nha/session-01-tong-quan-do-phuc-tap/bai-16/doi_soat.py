"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """Ghép từng mã với một vị trí chưa dùng. O(n²) thời gian, O(n) bộ nhớ."""
    if len(ours) != len(carrier):
        return False

    carrier_codes = [normalize_code(code) for code in carrier]
    matched = [False] * len(carrier_codes)

    for order in ours:
        code = normalize_code(order)
        for index, candidate in enumerate(carrier_codes):
            if not matched[index] and candidate == code:
                matched[index] = True
                break
        else:
            return False
    return True


def same_orders_v2(ours, carrier):
    """So hai bản đã chuẩn hóa và sắp xếp. O(n log n) thời gian, O(n) bộ nhớ."""
    if len(ours) != len(carrier):
        return False

    ours_sorted = sorted(normalize_code(code) for code in ours)
    carrier_sorted = sorted(normalize_code(code) for code in carrier)
    return ours_sorted == carrier_sorted


def reconcile_message(ours, carrier):
    """Dùng v2 để đối soát. O(n log n) thời gian, O(n) bộ nhớ khi hai bên cùng cỡ."""
    ours_count = len(ours)
    carrier_count = len(carrier)
    if ours_count != carrier_count:
        return f"Lệch: số đơn khác nhau ({ours_count} và {carrier_count})."
    if ours_count == 0:
        return "Chưa có đơn để đối soát."
    if same_orders_v2(ours, carrier):
        return f"Khớp {ours_count} đơn."
    return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)
