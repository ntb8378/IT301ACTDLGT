"""Đọc phiếu nhập kho trên KiotViet và bảng test cho các dòng phải báo lỗi."""

MESSAGES = [
    "dòng phải có 3 cột",
    "mã hàng không hợp lệ",
    "số lượng phải là số nguyên",
    "số lượng phải lớn hơn 0",
    "đơn giá phải là số nguyên",
]

ERROR_CASES = [
    ("SP01;5", MESSAGES[0]),              # Thiếu cột (chỉ 2 cột)
    ("SP01;5;20;ghi chú", MESSAGES[0]),   # Thừa cột (4 cột)
    ("", MESSAGES[0]),                    # Dòng rỗng (1 cột)
    ("SP1;5;20", MESSAGES[1]),            # Mã thiếu chữ số (chỉ 1 chữ số)
    ("AB01;x;y", MESSAGES[1]),            # Sai tiền tố mã (ưu tiên báo lỗi mã trước số lượng/đơn giá)
    ("SP01;-3;20", MESSAGES[2]),          # Số lượng có dấu âm
    ("SP01;2.5;20", MESSAGES[2]),         # Số lượng là số thập phân
    ("SP01;;20", MESSAGES[2]),            # Cột số lượng rỗng
    ("SP01;0;20", MESSAGES[3]),           # Số lượng bằng 0
    ("SP02;000;15", MESSAGES[3]),         # Số lượng toàn số 0 ("000")
    ("SP01;5;20.5", MESSAGES[4]),         # Đơn giá là số thập phân
    ("SP01;5;", MESSAGES[4]),             # Cột đơn giá rỗng
]


def parse_line(line):
    """Đọc dòng "mã;số lượng;đơn giá" thành (mã, số lượng, đơn giá); dòng sai thì báo ValueError với lời báo trong MESSAGES."""
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError(MESSAGES[0])

    code = parts[0].strip().upper()
    qty_text = parts[1].strip()
    price_text = parts[2].strip()

    if len(code) != 4 or code[:2] != "SP" or not (code[2:].isascii() and code[2:].isdigit()):
        raise ValueError(MESSAGES[1])

    if not (qty_text.isascii() and qty_text.isdigit()):
        raise ValueError(MESSAGES[2])

    qty = int(qty_text)
    if qty == 0:
        raise ValueError(MESSAGES[3])

    if not (price_text.isascii() and price_text.isdigit()):
        raise ValueError(MESSAGES[4])

    return code, qty, int(price_text)


def read_receipt(lines):
    """Đọc cả phiếu: trả (list dòng hợp lệ đã đọc, list "dòng k: <lời báo lỗi>"); một dòng sai không làm dừng các dòng sau."""
    items = []
    errors = []
    for idx, line in enumerate(lines, 1):
        try:
            items.append(parse_line(line))
        except ValueError as error:
            errors.append(f"dòng {idx}: {error}")
    return items, errors


def check_error_table(cases):
    """List số thứ tự (từ 1) các dòng (line, text) KHÔNG đạt: parse_line không báo ValueError, hoặc lời báo khác text."""
    failed_rows = []
    for idx, (line, expected_msg) in enumerate(cases, 1):
        try:
            parse_line(line)
        except ValueError as error:
            if str(error) != expected_msg:
                failed_rows.append(idx)
        else:
            failed_rows.append(idx)
    return failed_rows


def coverage(cases):
    """Từ điển lời báo lỗi → số dòng của bảng chờ lời báo đó, đủ cả năm lời báo của MESSAGES."""
    counts = {msg: 0 for msg in MESSAGES}
    for _, expected_msg in cases:
        if expected_msg in counts:
            counts[expected_msg] += 1
    return counts


if __name__ == "__main__":
    receipt = ["SP01;5;20", " sp07 ; 12 ; 0", "SP02;0;15", "SP3;4;10", "SP04;ba;10", "SP05;2", "SP06;3;x"]
    items, errors = read_receipt(receipt)
    print(items)
    for error in errors:
        print(error)
    print("Bảng lỗi của bạn:", len(ERROR_CASES), "dòng, không đạt:", check_error_table(ERROR_CASES))
    print(sorted(coverage(ERROR_CASES).values()))
