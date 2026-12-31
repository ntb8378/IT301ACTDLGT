# Phân tích lỗi: công cụ phát hiện hàm sửa dữ liệu đầu vào

## 1. Chạy tay với ai_cheapest

| Thời điểm | before[0] | args[0] | Cùng một danh sách? |
|---|---|---|---|
| Sau dòng before = list(args) | [30, 10, 20] | [30, 10, 20] | Có |
| Sau lời gọi hàm | [10, 20, 30] | [10, 20, 30] | Có |

## 2. Lỗi bản chụp không phải bản sao

`before = list(args)` chỉ tạo danh sách ngoài chứa chính tham số `args[0]`, tức hai phần tử cùng trỏ tới một list. Sau `prices.sort()`, cả `before[0]` và `args[0]` đều là `[10, 20, 30]`, nên `old != new` là `False`. Phải sao chép nội dung từng tham số: dùng `list(arg)` cho list và `dict(arg)` cho dict.

## 3. Lỗi chỉ xét tham số thứ nhất

Lệnh `return "giữ nguyên dữ liệu"` đang thụt lề trong vòng `for`, ngay sau `if`; vì vậy lần đầu tiên chỉ mới xét tham số thứ nhất rồi thoát ngay. Nó phải đặt sau vòng lặp, sau khi đã xét hết mọi tham số.

## 4. Lỗi đánh số

Mã hiện tại dùng `enumerate(...)` mặc định bắt đầu từ 0. Phải dùng `enumerate(..., start=1)` để tham số đầu tiên là thứ 1.

## 5. Hàm báo lỗi

`ai_first([])` làm `func(*args)` ném `IndexError`, không có `try/except` nên công cụ dừng và không có dòng kết quả. Sau khi sửa, lỗi được bắt và công cụ vẫn phải so dữ liệu: `giữ nguyên dữ liệu (hàm báo IndexError)`.

Ví dụ hàm vừa sửa dữ liệu vừa báo lỗi:

```python
def drain(codes):
    while True:
        codes.pop()
```

Gọi `drain([1, 2, 3])` mong đợi: `sửa tham số thứ 1: [1, 2, 3] → [] (hàm báo IndexError)`.

## 6. Bốn hàm được viết

| Hàm | Có tác dụng phụ? | Dòng viết lại |
|---|---|---|
| `total` | Không | `return sum(prices)` |
| `ai_cheapest` | Có, `sort()` sửa `prices` | `return sorted(prices)[:k]` |
| `ai_merge` | Có, `append()` sửa `day_orders` | `return list(day_orders) + list(night_orders)` |
| `ai_restock` | Có, gán khóa sửa `stock` | `new_stock = dict(stock); new_stock[code] = new_stock.get(code, 0) + quantity; return new_stock` |
| `ai_first` | Không | `return prices[0]` |

## 7. ai_merge với ca đêm rỗng

Với `night_orders = []`, vòng lặp không gọi `append()` nên `day_orders` không thay đổi. Công cụ đang so dữ liệu trước/sau là nên kết luận giữ nguyên; điều này cho thấy dữ liệu thử rỗng không kích hoạt nhánh tác dụng phụ.

## 8. Bộ dữ liệu thử

| Lời gọi | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Hàm sửa tham số thứ hai: `move([7, 8], [])` | `sửa tham số thứ 2: [] → [7]` | `sửa tham số thứ 2: [] → [7]` |
| Hàm sửa cả hai tham số: `swap_first([1], [2])` | `sửa tham số thứ 1: [1] → [2]` | `sửa tham số thứ 1: [1] → [2]` |
| Tham số không phải list: `max(3, 9)` | `giữ nguyên dữ liệu` | `giữ nguyên dữ liệu` |
| Hàm không có tham số: `lambda: 5` | `giữ nguyên dữ liệu` | `giữ nguyên dữ liệu` |
| Hàm sửa rồi trả lại như cũ: `sort_back([3, 1, 2])` | `giữ nguyên dữ liệu` | `giữ nguyên dữ liệu` |
