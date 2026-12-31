"""Phiếu phản biện tự động cho hàm "k mặt hàng bán chạy nhất" do công cụ hỗ trợ viết trên KiotViet."""
import random


def best_brute(sales, k):
    """Có sẵn. Bản đối chứng: k số lượng bán cao nhất, từ cao xuống thấp; k lớn hơn số mặt hàng thì trả tất cả."""
    return sorted(sales, reverse=True)[:k]


def ai_best_a(sales, k):
    """Có sẵn. Mã do công cụ hỗ trợ viết, bản A."""
    sales.sort(reverse=True)
    return sales[:k]


def ai_best_b(sales, k):
    """Có sẵn. Mã do công cụ hỗ trợ viết, bản B."""
    rest = list(sales)
    result = []
    for _ in range(k):
        best = max(rest)
        result.append(best)
        rest.remove(best)
    return result


def ai_best_c(sales, k):
    """Có sẵn. Mã do công cụ hỗ trợ viết, bản C."""
    return sorted(sales)[-k:]


def ai_best_d(sales, k):
    """Có sẵn. Mã do công cụ hỗ trợ viết, bản D."""
    return sorted(sales, reverse=True)[:k]


def make_cases(seed, count):
    """Có sẵn. count bộ (sales, k): 0 đến 6 số từ 0 đến 9; k từ 0 đến số mặt hàng cộng 1."""
    rng = random.Random(seed)
    cases = []
    for _ in range(count):
        sales = [rng.randint(0, 9) for _ in range(rng.randint(0, 6))]
        cases.append((sales, rng.randint(0, len(sales) + 1)))
    return cases


TABLE = [(([], 0), []), (([7], 1), [7]), (([5, 5, 5], 2), [5, 5]), (([3, 9, 4], 2), [9, 4]), (([3, 9], 5), [9, 3]), (([3, 9], 0), [])]



def table_step(func, table):
    """Bước 2: list số thứ tự (từ 1) các dòng ((sales, k), expected) không đạt; hàm báo lỗi cũng là không đạt."""
    failed_rows = []
    for idx, ((sales, k), expected) in enumerate(table, 1):
        # Truyền bản sao list(sales) để hàm phản biện (như bản A) không làm hỏng bảng TABLE.
        trial_sales = list(sales)
        try:
            got = func(trial_sales, k)
        except Exception:
            failed_rows.append(idx)
            continue
        if got != expected:
            failed_rows.append(idx)
    return failed_rows


def compare_step(func, brute, cases):
    """Bước 3: số bộ (sales, k) làm func khác brute; func báo lỗi cũng tính là khác; mỗi hàm nhận bản sao."""
    wrong = 0
    for sales, k in cases:
        # Tạo bản sao riêng cho cả brute và func để hai lời gọi hoàn toàn độc lập.
        expected = brute(list(sales), k)
        try:
            got = func(list(sales), k)
        except Exception:
            wrong += 1
            continue
        if got != expected:
            wrong += 1
    return wrong


def side_effect_step(func, table):
    """List số thứ tự (từ 1) các dòng mà danh sách truyền vào bị đổi sau lời gọi; hàm báo lỗi vẫn được xét."""
    changed_rows = []
    for idx, ((sales, k), _) in enumerate(table, 1):
        # Tạo bản sao để so sánh sau lời gọi mà không làm biến đổi sales gốc trong table.
        probe_sales = list(sales)
        try:
            func(probe_sales, k)
        except Exception:
            pass
        if probe_sales != sales:
            changed_rows.append(idx)
    return changed_rows


def decide(failed_rows, wrong, total, changed_rows):
    """Quyết định: "giữ" nếu cả ba bước đều sạch; "loại bỏ" nếu sai hơn nửa số bộ đối chiếu; còn lại "sửa"."""
    if not failed_rows and wrong == 0 and not changed_rows:
        return "giữ"
    if total > 0 and wrong * 2 > total:
        return "loại bỏ"
    return "sửa"


def review(name, func, brute, table, cases):
    """Năm dòng của phiếu phản biện một hàm."""
    failed_rows = table_step(func, table)
    wrong = compare_step(func, brute, cases)
    changed_rows = side_effect_step(func, table)
    decision = decide(failed_rows, wrong, len(cases), changed_rows)

    passed = len(table) - len(failed_rows)
    if failed_rows:
        bad_text = ", ".join(str(row) for row in failed_rows)
        b2_line = f"  B2 test biên: {passed}/{len(table)} dòng đạt, không đạt: dòng {bad_text}"
    else:
        b2_line = f"  B2 test biên: {passed}/{len(table)} dòng đạt"

    b3_line = f"  B3 đối chiếu: sai {wrong}/{len(cases)} bộ"
    if changed_rows:
        changed_text = ", ".join(str(row) for row in changed_rows)
        side_line = f"  tác dụng phụ: sửa dữ liệu ở dòng {changed_text}"
    else:
        side_line = "  tác dụng phụ: không"

    return [
        name,
        b2_line,
        b3_line,
        side_line,
        f"  quyết định: {decision}",
    ]


if __name__ == "__main__":
    cases = make_cases(23, 200)
    for name, func in [("ai_best_a", ai_best_a), ("ai_best_b", ai_best_b), ("ai_best_c", ai_best_c), ("ai_best_d", ai_best_d)]:
        for line in review(name, func, best_brute, TABLE, cases):
            print(line)
