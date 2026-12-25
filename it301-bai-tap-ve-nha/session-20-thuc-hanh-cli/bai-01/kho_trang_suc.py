"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    norm_code = code.strip().upper()
    if len(norm_code) != 7 or norm_code[:3] != "PNJ" or not (norm_code[3:].isascii() and norm_code[3:].isdigit()):
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    return norm_code


def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng thư viện tìm nhị phân, in, index(); không sửa items.
    """
    lo = 0
    hi = len(items) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1
        mid_code = items[mid][0]
        if mid_code == code:
            return mid, steps
        if mid_code < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, steps


def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết."""
    lo = 0
    hi = len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid][0] < code:
            lo = mid + 1
        else:
            hi = mid
    return lo


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    norm_code = check_code(code)
    pos = insert_position(items, norm_code)
    if pos < len(items) and items[pos][0] == norm_code:
        raise ValueError(f"Mã sản phẩm đã có: {norm_code}")

    clean_name = name.strip()
    if not (1 <= len(clean_name) <= 30):
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")

    items.insert(pos, (norm_code, clean_name))
    return norm_code, pos
