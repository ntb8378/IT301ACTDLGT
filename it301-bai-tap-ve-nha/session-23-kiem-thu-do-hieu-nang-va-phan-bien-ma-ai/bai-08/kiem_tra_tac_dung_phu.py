import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def total(prices):
    # Có sẵn. Tổng giá trị đơn hàng.
    return sum(prices)


def ai_cheapest(prices, k):
    # Có sẵn. Mã do công cụ hỗ trợ viết: k giá thấp nhất. KHÔNG sửa hàm này.
    prices.sort()
    return prices[:k]


def ai_merge(day_orders, night_orders):
    # Có sẵn. Mã do công cụ hỗ trợ viết: gộp đơn ca ngày và ca đêm. KHÔNG sửa hàm này.
    for order in night_orders:
        day_orders.append(order)
    return day_orders


def ai_restock(stock, code, quantity):
    # Có sẵn. Mã do công cụ hỗ trợ viết: tồn kho mới sau khi nhập thêm. KHÔNG sửa hàm này.
    stock[code] = stock.get(code, 0) + quantity
    return stock


def ai_first(prices):
    # Có sẵn. Mã do công cụ hỗ trợ viết: giá đầu tiên của danh sách. KHÔNG sửa hàm này.
    return prices[0]


def check_input(func, args):
    # Gọi func(*args) rồi báo tham số đầu tiên bị sửa (đếm từ 1), hoặc "giữ nguyên dữ liệu".
    before = []
    for arg in args:
        if isinstance(arg, list):
            before.append(list(arg))
        elif isinstance(arg, dict):
            before.append(dict(arg))
        else:
            before.append(arg)

    error_name = None
    try:
        func(*args)
    except Exception as error:
        error_name = type(error).__name__

    suffix = f" (hàm báo {error_name})" if error_name is not None else ""
    for position, (old, new) in enumerate(zip(before, args), start=1):
        if old != new:
            return f"sửa tham số thứ {position}: {old} → {new}{suffix}"
    return "giữ nguyên dữ liệu" + suffix


if __name__ == "__main__":
    print("total      :", check_input(total, ([30, 10, 20],)))
    print("ai_cheapest:", check_input(ai_cheapest, ([30, 10, 20], 2)))
    print("ai_merge   :", check_input(ai_merge, ([101, 102], [201])))
    print("ai_merge   :", check_input(ai_merge, ([101, 102], [])))
    print("ai_restock :", check_input(ai_restock, ({"SP01": 5}, "SP02", 3)))
    print("ai_first   :", check_input(ai_first, ([],)))
