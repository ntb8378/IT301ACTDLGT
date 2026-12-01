"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


@lru_cache(maxsize=None)
def _choose_cached(n, k):
    if k == 0 or k == n:
        return 1
    return _choose_cached(n - 1, k - 1) + _choose_cached(n - 1, k)


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    # Đệ quy Pascal có ghi nhớ: O(nk) phép toán, O(nk) bộ nhớ.
    if k < 0 or k > n:
        return 0
    return _choose_cached(n, min(k, n - k))


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    # Tích từng bước bằng số nguyên: O(min(k, n-k)) phép toán, O(1) biến.
    if k < 0 or k > n:
        return 0
    steps = min(k, n - k)
    result = 1
    for i in range(1, steps + 1):
        result = result * (n - steps + i) // i
    return result


def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    # Dùng cách tính tích, không cần cache hay call stack đệ quy.
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    count = choose_count_v2(n, k)
    return f"Có {count} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
