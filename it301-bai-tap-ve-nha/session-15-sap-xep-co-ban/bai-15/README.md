
### 1. Bối cảnh & Vấn đề



Bạn là kỹ sư phần mềm trong nhóm trang chi tiết sản phẩm của Lazada.

Mỗi sản phẩm có danh sách **đánh giá** của khách, lưu theo **thứ tự gửi**: mỗi đánh giá là một bộ `(mã đánh giá, số sao)`, ví dụ `("DG01", 5)`, số sao từ 1 đến 5. Tab "Đánh giá nổi bật" hiện đánh giá theo quy tắc:

- Số sao **giảm dần** (5 sao trước).
- Cùng số sao: đánh giá **gửi trước đứng trước** (khách gửi sớm không bị đẩy xuống vì người khác gửi sau).
- Hàm trả về **list mới**; list gốc phải giữ nguyên thứ tự gửi, vì tab "Mới nhất" dùng tiếp list này.

Một sản phẩm bán chạy có hàng nghìn đánh giá; nhiều đánh giá có cùng số sao.



Tệp `xep_danh_gia.py` trong thư mục khởi đầu:

```python
def sort_reviews(reviews):
    """Trả về list đánh giá mới, số sao giảm dần; cùng số sao thì đánh giá gửi trước đứng trước."""
    result = reviews
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j > 0 and result[j][1] <= current[1]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


if __name__ == "__main__":
    reviews = [("DG01", 5), ("DG02", 3), ("DG03", 4), ("DG04", 2)]
    print(sort_reviews(reviews))
```


Ba test trong `test_xep_danh_gia.py`: list đã xếp sẵn; một đánh giá cần chèn vào giữa; list một phần tử. Kết quả `pytest -q`: `3 passed in 0.01s`. Chạy đoạn cuối tệp:

```plaintext
[('DG01', 5), ('DG03', 4), ('DG02', 3), ('DG04', 2)]
```

Kết quả trông đúng. Nhiệm vụ của bạn là tìm ra những dữ liệu mà đoạn mã này **không** xử lý đúng.

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Đánh giá nhiều sao gửi sau:** đánh giá 5 sao đến sau một đánh giá 3 sao. Nó có lên được đầu danh sách không?

**Hướng 2 — Nhiều đánh giá cùng số sao:** ba đánh giá 4 sao gửi liên tiếp sau một đánh giá 5 sao. Thứ tự gửi của chúng còn giữ không?

**Hướng 3 — List gốc sau khi gọi:** in lại list truyền vào sau khi gọi hàm. Lời giải thích "trả về list mới" có đúng không?


### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**


**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân (gắn với bước nào của giải thuật Insertion sort), và bảng chạy tay (`i`, `j`, phép so sánh, list sau mỗi bước) trên dữ liệu ngắn nhất làm lộ lỗi.
- Đề xuất **giải pháp thứ hai** không dùng ý tưởng chèn (gợi ý: số sao chỉ có 5 giá trị). So sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O tốt nhất, xấu nhất), bộ nhớ phụ, thời gian đo với 10.000 đánh giá ngẫu nhiên bằng `timeit`, độ dễ đọc và bảo trì, mức phù hợp với trang sản phẩm. Nêu rõ bạn chọn giải pháp nào.

**(3) Sửa mã và cài giải pháp thứ hai (trong `xep_danh_gia.py`)**

- Sửa `sort_reviews` để hết mọi lỗi bạn tìm được; không đổi tên hàm, tham số; vẫn theo ý tưởng Insertion sort.
- Viết thêm hàm `sort_reviews_v2(reviews)` theo giải pháp thứ hai, cùng kết quả trên mọi đầu vào.
- Không dùng `sort()`, `sorted()`.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1) trên cả hai hàm, ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-15 rồi chép các tệp vào kho: `xep_danh_gia.py`, `test_xep_danh_gia.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã và viết thêm hàm trong `xep_danh_gia.py`.
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
