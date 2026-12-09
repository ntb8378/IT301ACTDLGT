# Bản tham khảo có hỗ trợ AI.
"""Gợi ý "chờ giá giảm" trên trang theo dõi giá sản phẩm Tiki."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def wait_days_v1(prices):
    """List: phần tử thứ i là số ngày từ ngày i tới ngày gần nhất sau đó có giá THẤP HƠN hẳn; không có thì 0."""
    result = [0] * len(prices)
    for i, price in enumerate(prices):
        for j in range(i + 1, len(prices)):
            if prices[j] < price:
                result[i] = j - i
                break
    return result


def wait_days_v2(prices):
    """Cùng kết quả với wait_days_v1, cài theo giải pháp thứ hai."""
    result = [0] * len(prices)
    pending = []
    for day, price in enumerate(prices):
        # Resolve the days for which this is the first strictly lower price.
        while pending and price < prices[pending[-1]]:
            earlier = pending.pop()
            result[earlier] = day - earlier
        pending.append(day)
    return result


def wait_message(prices, day):
    """Gợi ý cho khách đang xem sản phẩm ở ngày day (đếm từ 1), dùng giải pháp đã chọn."""
    if type(day) is not int or not 1 <= day <= len(prices):
        return "Ngày không hợp lệ."
    prefix = f"Ngày {day} ({money(prices[day - 1])}đ):"
    wait = wait_days_v2(prices)[day - 1]
    if wait == 0:
        return f"{prefix} chưa có ngày nào sau đó rẻ hơn."
    target = day + wait
    return f"{prefix} giá thấp hơn sau {wait} ngày (ngày {target}, {money(prices[target - 1])}đ)."


if __name__ == "__main__":
    history = [129000, 125000, 135000, 140000, 119000, 119000, 139000, 99000]
    print(wait_days_v2(history))
    for day in (1, 3, 5, 8, 9):
        print(wait_message(history, day))
    long = [(k * 7919) % 100003 + 50000 for k in range(200000)]
    print("200.000 ngày, ngày đầu:", wait_message(long, 1))
