"""Tính cước theo vùng và khối lượng cho GHN: mỗi vùng một bảng ngưỡng, tra mức bằng bisect."""
from bisect import bisect_left

TABLES = {
    "nội thành": ([500, 1000, 2000, 5000], [22000, 27000, 33000, 45000, 60000]),
    "ngoại thành": ([500, 1000, 3000], [30000, 35000, 42000, 65000]),
    "liên tỉnh": ([500, 1000, 2000, 3000, 5000], [32000, 37000, 45000, 52000, 68000, 90000]),
}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def table_error(limits, fees):
    """None nếu bảng hợp lệ (ngưỡng dương, tăng ngặt; số mức cước = số ngưỡng + 1), ngược lại chuỗi lý do."""
    if len(fees) != len(limits) + 1:
        return "số mức cước phải nhiều hơn số ngưỡng một"
    if not limits:
        return None
    if limits[0] <= 0:
        return "ngưỡng phải dương và tăng dần"
    for idx in range(1, len(limits)):
        if limits[idx] <= limits[idx - 1]:
            return "ngưỡng phải dương và tăng dần"
    return None


def _is_valid_weight(weight):
    """Khối lượng hợp lệ là số thực/nguyên dương (loại trừ bool)."""
    return isinstance(weight, (int, float)) and not isinstance(weight, bool) and weight > 0


def quote(zone, weight, tables):
    """Cước (đồng) của một kiện theo vùng và khối lượng (gam); dữ liệu sai trả chuỗi thông báo."""
    norm_zone = normalize(zone)
    if norm_zone not in tables:
        return f"Vùng không hợp lệ: {norm_zone}"
    if not _is_valid_weight(weight):
        return f"Khối lượng không hợp lệ: {weight}"

    limits, fees = tables[norm_zone]
    # Kiểm tra bảng cước trước khi tra để từ chối bảng lỗi (ngưỡng trùng, âm/0, lệch số mức).
    err = table_error(limits, fees)
    if err is not None:
        return f"Bảng cước lỗi ({norm_zone}): {err}"

    # Chọn bisect_left vì quy tắc "đến X g" gồm cả mốc X: mọi ngưỡng < weight nằm bên trái chỉ số trả về.
    idx = bisect_left(limits, weight)
    return fees[idx]


def quote_many(orders, tables):
    """Dòng cước của từng đơn (mã, vùng, gam) và dòng tổng; đơn lỗi in lý do, không cộng vào tổng."""
    # Tiền kiểm tra mỗi bảng đúng một lần thay vì kiểm tra lặp lại ở từng đơn trong 100.000 đơn.
    table_errors = {
        zone: table_error(limits, fees)
        for zone, (limits, fees) in tables.items()
    }
    lines = []
    total = 0

    for order_id, zone, weight in orders:
        norm_zone = normalize(zone)
        if norm_zone not in tables:
            lines.append(f"{order_id} | lỗi: Vùng không hợp lệ: {norm_zone}")
            continue
        if not _is_valid_weight(weight):
            lines.append(f"{order_id} | lỗi: Khối lượng không hợp lệ: {weight}")
            continue
        err = table_errors[norm_zone]
        if err is not None:
            lines.append(f"{order_id} | lỗi: Bảng cước lỗi ({norm_zone}): {err}")
            continue

        limits, fees = tables[norm_zone]
        fee = fees[bisect_left(limits, weight)]
        total += fee
        lines.append(f"{order_id} | {norm_zone} | {weight} g | {fee}")

    lines.append(f"Tổng cước: {total}")
    return lines


if __name__ == "__main__":
    orders = [("GH101", "Nội thành", 500), ("GH102", " ngoại thành ", 3000), ("GH103", "liên tỉnh", 3001),
              ("GH104", "LIÊN TỈNH", 120), ("GH105", "hải đảo", 800), ("GH106", "nội thành", 0)]
    for line in quote_many(orders, TABLES):
        print(line)
    broken = {"nội thành": ([500, 500, 2000], [22000, 27000, 33000, 45000])}
    print(quote("nội thành", 700, broken))
    print(quote("nội thành", 700, {"nội thành": ([500, 1000], [22000, 27000])}))
