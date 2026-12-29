"""Đếm số cách ghép hai sản phẩm dùng hết mã giảm giá của sàn Sendo: hai giải pháp cùng kết quả."""
import random
import timeit


def make_prices():
    """Có sẵn. Giá (nghìn đồng) của các sản phẩm trong một gian hàng, theo thứ tự đăng bán; nhiều sản phẩm cùng giá."""
    return [120, 80, 200, 120, 150, 50, 80, 120, 170, 100]


def check_voucher(text):
    """Có sẵn. Giá trị mã giảm giá (nghìn đồng) là số nguyên từ 1 đến 100000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 100000:
        raise ValueError("Mã giảm giá phải là số nguyên từ 1 đến 100000")
    return int(t)


def count_pairs_v1(prices, voucher):
    """Giải pháp 1: thử mọi cặp vị trí i < j, đếm số cặp có tổng đúng bằng voucher."""
    n = len(prices)
    total = 0
    for i in range(n):
        for j in range(i + 1, n):
            if prices[i] + prices[j] == voucher:
                total += 1
    return total


def count_pairs_v2(prices, voucher):
    """Giải pháp 2: duyệt một lượt, từ điển ghi số lần mỗi giá đã xuất hiện; kết quả phải bằng giải pháp 1."""
    seen_counts = {}
    total = 0
    for price in prices:
        # Tra số lượng giá bù đã gặp trước đó (i < j), rồi mới cập nhật giá hiện tại.
        total += seen_counts.get(voucher - price, 0)
        seen_counts[price] = seen_counts.get(price, 0) + 1
    return total


def choose(which):
    """Trả hàm đếm theo lựa chọn "1" hoặc "2" (cho phép khoảng trắng); khác thì báo lỗi."""
    w = which.strip()
    if w == "1":
        return count_pairs_v1
    if w == "2":
        return count_pairs_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def count_many(count, prices, text):
    """text dạng "200; 240": trả list (voucher, số cách ghép) theo thứ tự nhập, dùng hàm count được truyền vào. Rỗng thì báo lỗi; mã thứ k sai thì báo kèm số thứ tự."""
    parts = [part.strip() for part in text.split(";") if part.strip()]
    if not parts:
        raise ValueError("Chưa nhập mã giảm giá nào")

    vouchers = []
    for idx, part in enumerate(parts, 1):
        try:
            vouchers.append(check_voucher(part))
        except ValueError as error:
            raise ValueError(f"Mã thứ {idx}: {error}")

    return [(voucher, count(prices, voucher)) for voucher in vouchers]


def benchmark(sizes=(500, 1000, 2000)):
    """Có sẵn. Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): n giá ngẫu nhiên từ 1 đến 300, voucher 300; hạt giống 22."""
    rows = []
    for size in sizes:
        rng = random.Random(22)
        prices = [rng.randint(1, 300) for _ in range(size)]
        rows.append((size, timeit.timeit(lambda: count_pairs_v1(prices, 300), number=1) * 1000,
                     timeit.timeit(lambda: count_pairs_v2(prices, 300), number=1) * 1000))
    return rows
