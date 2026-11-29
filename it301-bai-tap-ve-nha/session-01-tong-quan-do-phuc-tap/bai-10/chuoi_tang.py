"""Tìm chuỗi ngày doanh thu tăng liên tiếp dài nhất của gian hàng trên Shopee."""


def longest_growth_streak(revenues):
    """Trả về (độ dài, ngày bắt đầu tính từ 1, số lần so sánh doanh thu)."""
    if not revenues:
        return (0, None, 0)

    current_length = best_length = 1
    current_start = best_start = 1
    comparisons = 0

    # Mỗi cặp ngày liền nhau được xét một lần, không cần danh sách phụ.
    for index in range(1, len(revenues)):
        comparisons += 1
        if revenues[index] > revenues[index - 1]:
            current_length += 1
        else:
            current_length = 1
            current_start = index + 1

        # Chỉ thay kỷ lục khi dài hơn để giữ chuỗi sớm nhất nếu hòa.
        if current_length > best_length:
            best_length = current_length
            best_start = current_start

    return (best_length, best_start, comparisons)


def streak_message(revenues):
    """Trả về thông báo chuỗi tăng cho người bán."""
    length, start, _ = longest_growth_streak(revenues)
    if length == 0:
        return "Chưa có dữ liệu doanh thu."
    if length == 1:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."

    end = start + length - 1
    return f"Chuỗi tăng dài nhất: {length} ngày, từ ngày {start} đến ngày {end}."


if __name__ == "__main__":
    week = [12, 15, 15, 18, 21, 25, 20, 22, 30]
    print("Tháng 11:", longest_growth_streak(week))
    print(streak_message(week))
    print(streak_message([5, 7, 9, 3, 4, 6]))
    print(streak_message([9, 8, 6, 6, 2]))
    print(streak_message([4, 6, 2, 3, 5, 8]))
    print(streak_message([10]))
    print(streak_message([]))
    print("1.000 ngày:", longest_growth_streak(list(range(1000)))[2], "lần so sánh")
