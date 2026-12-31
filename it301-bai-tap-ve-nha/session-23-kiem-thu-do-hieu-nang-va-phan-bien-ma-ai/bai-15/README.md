# Phản biện mã được viết: gợi ý mặt hàng cần nhập trước trên KiotViet

### 1. Bối cảnh & Vấn đề

![Hàm gợi ý nhập hàng được viết qua cả ba test; sáng hôm sau danh sách tồn kho của cửa hàng thiếu mất hai dòng.](minh_hoa.png)

*Hàm gợi ý nhập hàng được viết qua cả ba test; sáng hôm sau danh sách tồn kho của cửa hàng thiếu mất hai dòng.*

Bạn là kỹ sư phần mềm trong nhóm kho hàng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Màn hình "Gợi ý nhập hàng" hiện `k` mặt hàng cần nhập trước. Yêu cầu nghiệp vụ:

- Đầu vào: `stock` là list các bộ `(mã hàng, số tồn)` theo thứ tự nhập, và số `k`.
- Đầu ra: list `k` **mã hàng có tồn ít nhất**, tồn ít xếp trước; hai mặt hàng **bằng tồn** thì **mã nhỏ hơn xếp trước**.
- `k` lớn hơn số mặt hàng thì trả **tất cả**; `k` nhỏ hơn hoặc bằng 0 trả list rỗng.
- **Không sửa** `stock`: các màn hình khác đang dùng chính danh sách đó.
- Cửa hàng lớn có 20.000 mặt hàng và xem 10.000 dòng gợi ý; hàm phải xong trong 2 giây.

Một bạn trong nhóm nhờ công cụ hỗ trợ viết hàm bằng một câu: "viết hàm lấy k mặt hàng tồn ít nhất". Đây là bài **phản biện mã được tạo** (mức nâng cao) theo quy trình năm bước của Lesson 03: mã chạy được, ba test đi kèm đều xanh, nhưng bạn phải tự tìm dữ liệu làm lộ lỗi, sửa, và chứng minh bằng test và số đo.

### 2. Mã được tạo

Tệp `nhap_hang_ai.py` trong thư mục khởi đầu:

```python
def restock_list(stock, k):
    """k mã hàng có tồn ít nhất, tồn ít xếp trước; stock là list (mã, tồn)."""
    result = []
    for _ in range(k):
        lowest = min(stock, key=lambda item: item[1])
        result.append(lowest[0])
        stock.remove(lowest)
    return result


def restock_line(stock, k):
    """Dòng gợi ý nhập hàng cho chủ cửa hàng."""
    return "Cần nhập trước: " + ", ".join(restock_list(stock, k))


if __name__ == "__main__":
    stock = [("SP01", 9), ("SP02", 2), ("SP03", 5), ("SP04", 12)]
    print(restock_list(stock, 2))
    print(restock_line(stock, 3))
```


Ba test trong `test_nhap_hang_ai.py`: hai mã tồn ít nhất; dòng gợi ý; `k = 0`. Kết quả `pytest -q`: `3 passed in 0.01s`. Chạy đoạn cuối tệp:

```plaintext
['SP02', 'SP03']
Traceback (most recent call last):
  ...
    lowest = min(stock, key=lambda item: item[1])
ValueError: min() iterable argument is empty
```

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Bước 2, test biên:** đi đủ năm nhóm (rỗng, một phần tử, có trùng, đã xếp hoặc đảo ngược, không tồn tại). Với hàm này, "có trùng" là hai mặt hàng bằng tồn; "không tồn tại" là `k` vượt quá số mặt hàng.

**Hướng 2 — Dữ liệu sau lời gọi:** in `stock` trước và sau khi gọi hàm. Dòng thứ hai của đoạn chạy thử ở mục 2 in ra mấy mã, trong khi `k = 3`?

**Hướng 3 — Bước 3, đối chiếu:** viết một bản đối chứng thật đơn giản rồi so trên 200 bộ ngẫu nhiên nhỏ (hạt giống cố định, số tồn từ 0 đến 4 để hay có mặt hàng bằng tồn). Nhớ truyền bản sao.

**Hướng 4 — Bước 4, chi phí ẩn:** `min(stock, ...)` và `stock.remove(...)` mỗi lần tốn bao nhiêu? Đo bằng `timeit` với 2.000, 4.000, 8.000 mặt hàng và `k = n / 2`: n gấp đôi thì thời gian gấp mấy?

### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**


**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân, bước nào trong năm bước bắt được, và dữ liệu ngắn nhất làm lộ lỗi.

**(3) Sửa mã (trong `nhap_hang_ai.py`)**

- Sửa `restock_list` để hết mọi lỗi bạn tìm được; không đổi tên hàm, tham số, chuỗi của `restock_line`.
- Thời gian không quá O(n log n); không sửa `stock`; không dùng `heapq`, `collections`.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1), ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.
- Đo lại bằng `timeit` ở ba cỡ dữ liệu như trên và với 20.000 mặt hàng, `k = 10.000`; ghi vào bảng số đo.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-15 rồi chép các tệp vào kho: `nhap_hang_ai.py`, `test_nhap_hang_ai.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `nhap_hang_ai.py`.
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
