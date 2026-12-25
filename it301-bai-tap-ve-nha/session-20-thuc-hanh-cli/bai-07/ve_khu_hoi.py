"""Ghép vé khứ hồi Bamboo Airways trong ngân sách: hai giải pháp cùng kết quả, đổi giải pháp, đo so sánh."""
from bisect import bisect_left, bisect_right
import random
import timeit


def make_flights():
    """Có sẵn. Dữ liệu mẫu: chiều đi Hà Nội - TP.HCM và chiều về, mỗi chuyến là (mã chuyến, giá vé); chưa xếp."""
    outs = [("QH201", 1290000), ("QH203", 1590000), ("QH205", 990000), ("QH207", 2190000), ("QH209", 1590000)]
    rets = [("QH202", 1390000), ("QH204", 890000), ("QH206", 1790000), ("QH208", 1390000), ("QH210", 2490000)]
    return outs, rets


def money(value):
    """Có sẵn. 2980000 -> "2.980.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 1 đến 100000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1 <= int(t) <= 100000000:
        raise ValueError("Ngân sách phải là số nguyên từ 1 đến 100000000")
    return int(t)


def better(candidate, best):
    """Có sẵn. Cặp (mã đi, mã về, tổng) candidate tốt hơn best không: tổng lớn hơn; cùng tổng thì mã đi nhỏ hơn, rồi mã về nhỏ hơn."""
    if best is None:
        return True
    return (-candidate[2], candidate[0], candidate[1]) < (-best[2], best[0], best[1])


def best_pair_v1(outs, rets, budget):
    """Giải pháp 1: thử mọi cặp (chuyến đi, chuyến về); trả (mã đi, mã về, tổng) tốt nhất có tổng <= budget, hoặc None."""
    if not outs or not rets:
        return None
    best = None
    for out_code, out_price in outs:
        for ret_code, ret_price in rets:
            total = out_price + ret_price
            if total <= budget:
                cand = (out_code, ret_code, total)
                if better(cand, best):
                    best = cand
    return best


def best_pair_v2(outs, rets, budget):
    """Giải pháp 2: cùng kết quả với giải pháp 1; xếp một bản sao chiều về theo (giá, mã) rồi tìm nhị phân cho từng chuyến đi.

    Không sửa outs, rets; không thử mọi cặp.
    """
    if not outs or not rets:
        return None

    # Xếp bản sao chiều về theo (giá tăng dần, mã tăng dần) để giữ nguyên outs/rets gốc.
    sorted_rets = sorted(rets, key=lambda item: (item[1], item[0]))
    ret_prices = [price for _, price in sorted_rets]

    best = None
    for out_code, out_price in outs:
        remain = budget - out_price
        # bisect_right - 1 cho giá vé về lớn nhất <= remain.
        pos = bisect_right(ret_prices, remain) - 1
        if pos < 0:
            continue
        max_ret_price = ret_prices[pos]
        # Cùng giá về lớn nhất thì lấy chuyến đầu tiên (tức mã chuyến về nhỏ nhất).
        first_idx = bisect_left(ret_prices, max_ret_price)
        ret_code, ret_price = sorted_rets[first_idx]
        cand = (out_code, ret_code, out_price + ret_price)
        if better(cand, best):
            best = cand
    return best


def choose(which):
    """Trả hàm của giải pháp which ("1" hoặc "2")."""
    w = which.strip()
    if w == "1":
        return best_pair_v1
    if w == "2":
        return best_pair_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def many_budgets(find, outs, rets, text):
    """Đọc "3000000; 1.880.000" (bỏ phần rỗng); trả list (ngân sách, kết quả). Sai một ngân sách thì báo "Ngân sách thứ <k>: <lỗi>"."""
    parts = [part.strip() for part in text.split(";") if part.strip()]
    if not parts:
        raise ValueError("Chưa nhập ngân sách nào")

    results = []
    for idx, part in enumerate(parts, 1):
        try:
            budget = check_budget(part)
        except ValueError as error:
            raise ValueError(f"Ngân sách thứ {idx}: {error}")
        results.append((budget, find(outs, rets, budget)))
    return results


def fake_flights(rng, count, prefix):
    """Có sẵn. count chuyến giả, giá từ 500.000 đến 5.000.000, bước 10.000."""
    return [(prefix + "%05d" % k, rng.randrange(500000, 5000001, 10000)) for k in range(count)]


def benchmark(sizes=(300, 600, 1200)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): n chuyến mỗi chiều, ngân sách 4.000.000; hạt giống 20."""
    results = []
    for n in sizes:
        rng = random.Random(20)
        outs = fake_flights(rng, n, "D")
        rets = fake_flights(rng, n, "V")
        ms_v1 = timeit.timeit(lambda: best_pair_v1(outs, rets, 4000000), number=1) * 1000
        ms_v2 = timeit.timeit(lambda: best_pair_v2(outs, rets, 4000000), number=1) * 1000
        results.append((n, ms_v1, ms_v2))
    return results
