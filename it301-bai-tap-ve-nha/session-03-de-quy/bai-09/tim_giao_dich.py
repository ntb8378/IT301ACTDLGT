"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""
    # Dừng khi hết danh sách hoặc khi thấy mã đầu tiên.
    if index >= len(codes):
        return -1
    target = normalize(target)
    if normalize(codes[index]) == target:
        return index
    # Kết quả từ phần còn lại đã là vị trí trong danh sách gốc.
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""
    # Không còn giao dịch nào để đếm.
    if index >= len(codes):
        return 0
    target = normalize(target)
    matches_here = int(normalize(codes[index]) == target)
    # Ghép số lượt ở vị trí này với tổng của phần còn lại.
    return matches_here + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    code = normalize(target)
    if not code:
        return "Mã giao dịch trống, vui lòng nhập lại."
    index = find_transaction(codes, code)
    if index == -1:
        return f"Không tìm thấy giao dịch {code}."
    count = count_matches(codes, code)
    if count > 1:
        return f"Tìm thấy {code} ở dòng {index + 1} (mã xuất hiện {count} lần, cần kiểm tra trùng)."
    return f"Tìm thấy {code} ở dòng {index + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
