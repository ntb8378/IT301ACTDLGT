"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def _comes_before(prod_a, prod_b):
    """Sản phẩm đứng trước theo giá tăng dần; cùng giá thì mã nhỏ hơn đứng trước."""
    return prod_a[2] < prod_b[2] or (prod_a[2] == prod_b[2] and prod_a[0] < prod_b[0])


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    norm_code = code.strip().upper()
    if len(norm_code) != 6 or norm_code[:3] != "DMX" or not (norm_code[3:].isascii() and norm_code[3:].isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for existing_code, _, _ in products:
        if existing_code == norm_code:
            raise ValueError(f"Mã đã có: {norm_code}")

    norm_name = name.strip()
    if not norm_name:
        raise ValueError("Tên sản phẩm không được để trống")

    raw_price = price_text.strip()
    if not (raw_price.isascii() and raw_price.isdigit()):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price = int(raw_price)
    if not (10 <= price <= 100000):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([norm_code, norm_name, price])
    return norm_code


def _selection_sort(items):
    """Selection sort trên bản sao, trả số phép so sánh hai sản phẩm."""
    n = len(items)
    comparisons = 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if _comes_before(items[j], items[min_idx]):
                min_idx = j
        if min_idx != i:
            items[i], items[min_idx] = items[min_idx], items[i]
    return comparisons


def _bubble_sort(items):
    """Bubble sort có cờ dừng sớm, trả số phép so sánh hai sản phẩm."""
    n = len(items)
    comparisons = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if _comes_before(items[j + 1], items[j]):
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break
    return comparisons


def _insertion_sort(items):
    """Insertion sort đếm mọi lần so sánh hai sản phẩm (kể cả lần dừng vòng trong)."""
    comparisons = 0
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if _comes_before(key, items[j]):
                items[j + 1] = items[j]
                j -= 1
            else:
                break
        items[j + 1] = key
    return comparisons


_SORTERS = {
    "selection": _selection_sort,
    "bubble": _bubble_sort,
    "insertion": _insertion_sort,
}


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    sorter = _SORTERS.get(algorithm)
    if sorter is None:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    copied = [row[:] for row in products]
    comparisons = sorter(copied)
    return copied, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    results = []
    for n in sizes:
        rng = random.Random(5)
        data = [[f"DMX{i:04d}", f"SP {i}", rng.randint(10, 100000)] for i in range(n)]
        ms_selection = timeit.timeit(lambda: sort_products(data, "selection"), number=1) * 1000
        ms_bubble = timeit.timeit(lambda: sort_products(data, "bubble"), number=1) * 1000
        ms_insertion = timeit.timeit(lambda: sort_products(data, "insertion"), number=1) * 1000
        results.append((n, ms_selection, ms_bubble, ms_insertion))
    return results
