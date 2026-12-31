import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def revenue_brute(amounts):
    # Có sẵn. Bản đối chứng: tổng doanh thu của ca là tổng mọi hóa đơn.
    total = 0
    for amount in amounts:
        total += amount
    return total


def revenue_fast(amounts):
    # Có sẵn. Bản đang kiểm thử, còn lỗi: KHÔNG sửa hàm này.
    return sum(set(amounts))


def fails(amounts):
    # Có sẵn. True nếu bộ hóa đơn này làm hai hàm cho kết quả khác nhau.
    return revenue_fast(amounts) != revenue_brute(amounts)


def shrink(data, fails):
    # Thu nhỏ list data: bỏ thử từng phần tử từ trái sang; bản ngắn hơn vẫn lộ lỗi thì giữ và làm lại từ đầu.
    small = list(data)
    while True:
        removed = False
        for k in range(len(small)):
            smaller = small[:k] + small[k + 1:]
            if fails(smaller):
                small = smaller
                removed = True
                break
        if not removed:
            return small


def shrink_report(data, fails):
    # Dòng báo cáo thu nhỏ; bộ không làm lộ lỗi thì báo rõ.
    small = shrink(data, fails)
    if not fails(data):
        return f"{data}: bộ này không làm lộ lỗi"
    return f"{data} → {small} (bỏ {len(data) - len(small)} phần tử)"


if __name__ == "__main__":
    shift = [120, 85, 120, 60, 85, 300]
    print(shrink(shift, fails))
    print(shrink_report(shift, fails))
    print(shrink_report([55, 55, 70, 70], fails))
    print(shrink_report([0, 40, 0], fails))
    print(shift)
