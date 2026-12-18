"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1 (Insertion sort toàn bộ bản sao, O(n^2) xấu nhất/trung bình, O(n) bộ nhớ phụ):
    sắp xếp tăng dần toàn bộ danh sách sao chép rồi lấy phần tử thứ k (1-based); không sửa prices."""
    work = list(prices)
    for i in range(1, len(work)):
        key = work[i]
        j = i - 1
        while j >= 0 and work[j] > key:
            work[j + 1] = work[j]
            j -= 1
        work[j + 1] = key
    return work[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2 (Partial selection sort — chỉ chọn k lượt đầu, O(k*n) thời gian, O(n) bộ nhớ phụ):
    mỗi lượt đưa giá nhỏ nhất phần còn lại về đầu; không sửa prices."""
    work = list(prices)
    n = len(work)
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if work[j] < work[min_idx]:
                min_idx = j
        if min_idx != i:
            work[i], work[min_idx] = work[min_idx], work[i]
    return work[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp 2 (O(k*n)); kiểm tra dữ liệu trước."""
    if not prices:
        return "Không có sản phẩm"
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(prices):
        return f"k phải từ 1 đến {len(prices)}"
    price = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {price} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
