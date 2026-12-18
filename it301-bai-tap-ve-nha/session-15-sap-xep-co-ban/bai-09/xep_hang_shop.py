"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


def _is_valid_rating(rating):
    """Điểm đánh giá hợp lệ nằm trong đoạn [0, 5] (không nhận bool)."""
    return isinstance(rating, (int, float)) and not isinstance(rating, bool) and 0 <= rating <= 5


def _comes_before(entry_a, entry_b):
    """Trả True nếu shop entry_a đứng trước entry_b: điểm cao trước, bằng điểm thì mã nhỏ trước."""
    return entry_a[1] > entry_b[1] or (entry_a[1] == entry_b[1] and entry_a[0] < entry_b[0])


class SellerRanking:
    def __init__(self):
        # _table luôn giữ trạng thái đã xếp hạng; _ratings giúp tra trùng/tồn tại trong O(1) trung bình.
        self._table = []
        self._ratings = {}

    def _insert_sorted(self, entry):
        """Chèn entry vào đúng vị trí theo một lượt Insertion sort (không dùng sort/sorted/insert)."""
        self._table.append(entry)
        pos = len(self._table) - 1
        while pos > 0 and _comes_before(entry, self._table[pos - 1]):
            self._table[pos] = self._table[pos - 1]
            pos -= 1
        self._table[pos] = entry

    def _find_index(self, norm_code):
        """Tìm vị trí (0-based) của shop trong _table, tốn O(n)."""
        for idx, (code, _) in enumerate(self._table):
            if code == norm_code:
                return idx
        return -1

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        norm_code = normalize(code)
        if not is_valid_code(norm_code):
            return f"Mã không hợp lệ: {norm_code}"
        if not _is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"
        if norm_code in self._ratings:
            return f"Shop đã có: {norm_code}"

        self._ratings[norm_code] = rating
        self._insert_sorted((norm_code, rating))
        return f"Đã thêm {norm_code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        if not _is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"
        norm_code = normalize(code)
        if norm_code not in self._ratings:
            return f"Không có shop {norm_code}"

        old_rating = self._ratings[norm_code]
        idx = self._find_index(norm_code)
        # Bỏ shop khỏi bảng trước khi chèn lại để tránh trùng lặp và đúng thứ tự dù điểm tăng hay giảm.
        self._table.pop(idx)
        self._ratings[norm_code] = rating
        self._insert_sorted((norm_code, rating))
        return f"Đã cập nhật {norm_code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []
        return [
            f"{idx + 1}. {code} {rating} sao"
            for idx, (code, rating) in enumerate(self._table[:k])
        ]

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        norm_code = normalize(code)
        if norm_code not in self._ratings:
            return f"Không có shop {norm_code}"
        idx = self._find_index(norm_code)
        return f"{norm_code} đứng thứ {idx + 1}/{len(self._table)}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
