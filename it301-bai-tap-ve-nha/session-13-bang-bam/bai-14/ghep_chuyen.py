"""Ghép chuyến đi chung (cùng điểm đón, cùng điểm đến) cho dịch vụ đi chung của Xanh SM."""


def route_of(pickup, dropoff):
    """Có sẵn. Tuyến chuẩn hóa: tuple (điểm đón, điểm đến), bỏ khoảng trắng hai đầu, chữ in hoa."""
    return (pickup.strip().upper(), dropoff.strip().upper())


def match_v1(requests):
    """Giải pháp 1 (duyệt tuyến tính danh sách chờ, O(n^2) xấu nhất):
    (list cặp đã ghép theo thứ tự ghép, list khách còn chờ theo thứ tự đặt)."""
    pairs = []
    waiting_entries = []        # Mỗi phần tử là (mã_khách, tuyến), giữ thứ tự đặt

    for customer, pickup, dropoff in requests:
        route = route_of(pickup, dropoff)
        matched_index = None
        for idx, (_, waiting_route) in enumerate(waiting_entries):
            if waiting_route == route:
                matched_index = idx
                break

        if matched_index is not None:
            waiting_customer, _ = waiting_entries[matched_index]
            if waiting_customer != customer:
                pairs.append((waiting_customer, customer))
                waiting_entries.pop(matched_index)
        else:
            waiting_entries.append((customer, route))

    waiting = [customer for customer, _ in waiting_entries]
    return pairs, waiting


def match_v2(requests):
    """Giải pháp 2 (bảng băm dict tuyến -> khách đang chờ, O(n) trung bình): cùng kết quả với giải pháp 1."""
    pairs = []
    waiting_by_route = {}       # dict bảo toàn thứ tự chèn của tuyến đang chờ (Python 3.7+)

    for customer, pickup, dropoff in requests:
        route = route_of(pickup, dropoff)
        waiting_customer = waiting_by_route.get(route)
        if waiting_customer is not None:
            if waiting_customer != customer:
                pairs.append((waiting_customer, customer))
                waiting_by_route.pop(route)
        else:
            waiting_by_route[route] = customer

    return pairs, list(waiting_by_route.values())


def match_lines(requests):
    """Các dòng kết quả cho màn hình điều phối (dùng giải pháp 2 - bảng băm O(n))."""
    pairs, waiting = match_v2(requests)
    lines = [f"Ghép {first} + {second}" for first, second in pairs]
    if waiting:
        lines.append(f"Còn chờ: {', '.join(waiting)}")
    else:
        lines.append("Còn chờ: không có")
    return lines


if __name__ == "__main__":
    requests = [("KH01", "Mỹ Đình", "Nội Bài"), ("KH02", "Hoàn Kiếm", "Nội Bài"), ("KH03", "mỹ đình ", "nội bài"),
                ("KH04", "Nội Bài", "Mỹ Đình"), ("KH05", "Hoàn Kiếm", "Nội Bài"), ("KH06", "Mỹ Đình", "Nội Bài"),
                ("KH06", "Mỹ Đình", "Nội Bài"), ("KH07", "Cầu Giấy", "Hà Đông")]
    for line in match_lines(requests):
        print(line)
    print(match_v1(requests) == match_v2(requests))
