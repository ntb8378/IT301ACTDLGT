"""Ghép hai cuốn sách dùng hết phiếu quà tặng của Nhà sách Fahasa: bảng băm duyệt một lượt."""


def make_books():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, giá) theo thứ tự nhập kho, CHƯA xếp theo giá."""
    return [("FH101", "Dế Mèn phiêu lưu ký", 65000), ("FH102", "Tuổi thơ dữ dội", 120000), ("FH103", "Số đỏ", 85000),
            ("FH104", "Đất rừng phương Nam", 135000), ("FH105", "Truyện Kiều", 85000), ("FH106", "Nhật ký trong tù", 50000),
            ("FH107", "Vợ nhặt", 45000), ("FH108", "Lão Hạc", 115000)]


def money(value):
    """Có sẵn. 120000 -> "120.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 5000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 5000000")
    return int(t)


def find_pair(books, voucher):
    """Hai cuốn KHÁC NHAU có tổng giá đúng bằng voucher: trả (cuốn đứng trước, cuốn đứng sau) hoặc None. Duyệt books một lượt, dùng từ điển."""
    # Lưu giá -> cuốn gặp đầu tiên để ghép cặp nhanh O(1) trung bình và đảm bảo thứ tự kho.
    seen_by_price = {}
    for book in books:
        need = voucher - book[2]
        # Tra trước khi ghi để không bao giờ ghép một cuốn với chính nó.
        if need in seen_by_price:
            return seen_by_price[need], book
        if book[2] not in seen_by_price:
            seen_by_price[book[2]] = book
    return None


def find_many(books, text):
    """text dạng "200000; 170000": trả list (voucher, cặp hoặc None) theo thứ tự nhập. Rỗng thì báo lỗi; phiếu thứ k sai thì báo kèm số thứ tự."""
    parts = [part.strip() for part in text.split(";") if part.strip()]
    if not parts:
        raise ValueError("Chưa nhập phiếu nào")

    vouchers = []
    for idx, part in enumerate(parts, 1):
        try:
            vouchers.append(check_amount(part))
        except ValueError as error:
            raise ValueError(f"Phiếu thứ {idx}: {error}")

    return [(voucher, find_pair(books, voucher)) for voucher in vouchers]


def add_book(books, codes, code, name, price_text):
    """Thêm sách vào cuối books; codes là tập mã đang có (cập nhật luôn). Trả bộ (mã, tên, giá) đã thêm."""
    norm_code = code.strip().upper()
    if len(norm_code) != 5 or norm_code[:2] != "FH" or not (norm_code[2:].isascii() and norm_code[2:].isdigit()):
        raise ValueError("Mã sách phải có dạng FH và 3 chữ số")
    if norm_code in codes:
        raise ValueError(f"Mã sách đã có: {norm_code}")

    clean_name = name.strip()
    if not (1 <= len(clean_name) <= 40):
        raise ValueError("Tên sách phải có từ 1 đến 40 ký tự")

    price = check_amount(price_text)
    entry = (norm_code, clean_name, price)
    books.append(entry)
    codes.add(norm_code)
    return entry
