"""Nghiên cứu mở rộng: so sánh dict thường, collections.defaultdict và collections.Counter trên 400.000 giao dịch."""
from collections import Counter, defaultdict
import timeit

from bao_cao_giao_dich import report_fast, workload


def report_defaultdict(transactions, k):
    """Viết lại report_fast dùng defaultdict(lambda: [0, 0])."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")

    stats = defaultdict(lambda: [0, 0])
    for customer, amount in transactions:
        code = customer.strip().upper()
        entry = stats[code]
        if amount > 0:
            entry[0] += 1
            entry[1] += amount

    return [
        (code, entry[0], entry[1])
        for code, entry in stats.items()
        if entry[0] >= k
    ]


def report_counter(transactions, k):
    """Đếm số giao dịch hợp lệ bằng Counter và cộng tổng tiền bằng dict."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")

    counts = Counter()
    totals = {}
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in counts:
            counts[code] = 0
            totals[code] = 0
        if amount > 0:
            counts[code] += 1
            totals[code] += amount

    return [
        (code, counts[code], totals[code])
        for code in counts
        if counts[code] >= k
    ]


if __name__ == "__main__":
    data = workload(400000)
    k = 4

    res_dict = report_fast(data, k)
    res_dd = report_defaultdict(data, k)
    res_cnt = report_counter(data, k)
    print("Kết quả bằng nhau:", res_dict == res_dd == res_cnt)

    t_dict = timeit.timeit(lambda: report_fast(data, k), number=1) * 1000
    t_dd = timeit.timeit(lambda: report_defaultdict(data, k), number=1) * 1000
    t_cnt = timeit.timeit(lambda: report_counter(data, k), number=1) * 1000
    print(f"dict thường: {t_dict:.2f} ms")
    print(f"defaultdict: {t_dd:.2f} ms")
    print(f"Counter:     {t_cnt:.2f} ms")

    freq = Counter(c.strip().upper() for c, amt in data if amt > 0)
    print("Top 3 khách nhiều giao dịch nhất:", freq.most_common(3))
