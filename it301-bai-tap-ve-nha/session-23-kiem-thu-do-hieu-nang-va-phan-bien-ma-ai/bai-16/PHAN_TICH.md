# Phân tích và thiết kế: đọc phiếu nhập kho và bảng test báo lỗi

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về hoặc lỗi trong các bẫy |
|---|---|---|---|
| `parse_line` | `line`: `str` dạng `"mã;số lượng;đơn giá"` | `tuple[str, int, int]` gồm `(mã_in_hoa, số_lượng, đơn_giá)` | Bẫy 1 (nhiều lỗi): báo lỗi đầu tiên theo thứ tự 1→5; Bẫy 2 (khoảng trắng, chữ thường): `.strip().upper()` hợp lệ, đơn giá `0` hợp lệ; Bẫy 3 (`-3`, `2.5`): báo `ValueError("số lượng phải là số nguyên")`; Bẫy 4 (`""`, `"SP01;5;"`): báo đúng lỗi cột / đơn giá |
| `read_receipt` | `lines`: `list[str]` các dòng phiếu | `(items, errors)`: `items` là `list[tuple[str, int, int]]`, `errors` là `list[str]` dạng `"dòng k: <lời báo>"` | Dòng sai không làm dừng các dòng sau; `lines` rỗng trả `([], [])` |
| `check_error_table` | `cases`: `list[tuple[str, str]]` | `list[int]` (số thứ tự từ 1 các dòng không đạt, `[]` nếu mọi dòng đạt) | Bẫy 5: bắt được cả dòng hợp lệ đưa nhầm vào bảng lỗi lẫn dòng sai lời báo (không khớp cả câu) |
| `coverage` | `cases`: `list[tuple[str, str]]` | `dict[str, int]` đủ 5 khóa của `MESSAGES` ứng với số dòng chờ mỗi lời báo | Bảng rỗng trả tất cả `0`; lời báo lạ không thuộc `MESSAGES` được bỏ qua |

## 2. Giải thuật parse_line và lưu đồ

Các bước kiểm tra tuần tự (không dùng `try ... except`):
- **B1**: Tách `parts = line.split(";")`. Nếu `len(parts) != 3` → ném `ValueError("dòng phải có 3 cột")`.
- **B2**: Chuẩn hóa `code = parts[0].strip().upper()`, `qty_text = parts[1].strip()`, `price_text = parts[2].strip()`. Nếu `code` không có dạng `"SP"` kèm 2 chữ số ASCII → ném `ValueError("mã hàng không hợp lệ")`.
- **B3**: Nếu `qty_text` rỗng hoặc không chỉ gồm chữ số ASCII (`not (qty_text.isascii() and qty_text.isdigit())`) → ném `ValueError("số lượng phải là số nguyên")`.
- **B4**: Chuyển `qty = int(qty_text)`. Nếu `qty == 0` → ném `ValueError("số lượng phải lớn hơn 0")`.
- **B5**: Nếu `price_text` rỗng hoặc không chỉ gồm chữ số ASCII → ném `ValueError("đơn giá phải là số nguyên")`. Ngược lại trả `(code, qty, int(price_text))`.

```mermaid
flowchart TD
    S([Bắt đầu parse_line]) --> C1{len split ';' == 3?}
    C1 -- Không --> E1([ValueError: dòng phải có 3 cột])
    C1 -- Có --> C2{code là SP + 2 chữ số?}
    C2 -- Không --> E2([ValueError: mã hàng không hợp lệ])
    C2 -- Có --> C3{qty_text chỉ gồm chữ số?}
    C3 -- Không --> E3([ValueError: số lượng phải là số nguyên])
    C3 -- Có --> C4{int qty_text == 0?}
    C4 -- Có --> E4([ValueError: số lượng phải lớn hơn 0])
    C4 -- Không --> C5{price_text chỉ gồm chữ số?}
    C5 -- Không --> E5([ValueError: đơn giá phải là số nguyên])
    C5 -- Có --> OK([Trả code, qty, int price_text])
```

## 3. Thiết kế bảng ERROR_CASES

| Dòng phiếu | Kiểu sai | Lời báo chờ đợi | Vì sao các kiểm tra trước không báo |
|---|---|---|---|
| `"SP01;5"` | Thiếu cột (chỉ 2 cột) | `dòng phải có 3 cột` | Đây là kiểm tra đầu tiên (B1) |
| `"SP01;5;20;ghi chú"` | Thừa cột (4 cột) | `dòng phải có 3 cột` | Đây là kiểm tra đầu tiên (B1) |
| `""` | Dòng rỗng (`split(";")` ra 1 cột) | `dòng phải có 3 cột` | Đây là kiểm tra đầu tiên (B1) |
| `"SP1;5;20"` | Mã thiếu chữ số (1 chữ số) | `mã hàng không hợp lệ` | Đã tách thành 3 cột hợp lệ |
| `"AB01;x;y"` | Sai tiền tố mã (kèm lỗi số lượng, đơn giá) | `mã hàng không hợp lệ` | Đã có 3 cột; bước kiểm tra mã đứng trước bước số lượng & đơn giá |
| `"SP01;-3;20"` | Số lượng có dấu âm (`-`) | `số lượng phải là số nguyên` | Có 3 cột, mã `SP01` hợp lệ |
| `"SP01;2.5;20"` | Số lượng là số thập phân (`.`) | `số lượng phải là số nguyên` | Có 3 cột, mã `SP01` hợp lệ |
| `"SP01;;20"` | Cột số lượng rỗng | `số lượng phải là số nguyên` | Có 3 cột, mã `SP01` hợp lệ |
| `"SP01;0;20"` | Số lượng bằng `0` | `số lượng phải lớn hơn 0` | Có 3 cột, mã `SP01` hợp lệ, `"0"` toàn chữ số |
| `"SP02;000;15"` | Số lượng toàn chữ số `0` (`"000"`) | `số lượng phải lớn hơn 0` | Có 3 cột, mã `SP02` hợp lệ, `"000"` toàn chữ số |
| `"SP01;5;20.5"` | Đơn giá là số thập phân (`.`) | `đơn giá phải là số nguyên` | Có 3 cột, mã `SP01` hợp lệ, số lượng `5` nguyên `> 0` |
| `"SP01;5;"` | Cột đơn giá rỗng | `đơn giá phải là số nguyên` | Có 3 cột, mã `SP01` hợp lệ, số lượng `5` nguyên `> 0` |

## 4. Ba dòng của bảng viết bằng pytest

```python
import pytest
from dong_nhap_kho import MESSAGES, parse_line

@pytest.mark.parametrize("line, expected_msg", [
    ("AB01;x;y", MESSAGES[1]),
    ("SP01;-3;20", MESSAGES[2]),
    ("SP01;5;", MESSAGES[4]),
])
def test_ba_dong_bao_loi(line, expected_msg):
    with pytest.raises(ValueError, match=f"^{expected_msg}$"):
        parse_line(line)
```

**Vì sao không dùng `pytest.raises(Exception)`?**
Vì `Exception` là lớp cha quá rộng, bao trùm mọi lỗi lập trình vô tình xảy ra như `NameError`, `TypeError`, `IndexError`, `AttributeError`... Nếu trong `parse_line` có lỗi gõ nhầm tên biến hoặc truy cập sai chỉ số, `pytest.raises(Exception)` vẫn bắt được và cho test pass giả tạo, che lấp lỗi thật. Dùng `pytest.raises(ValueError, match=...)` buộc hàm phải ném đúng loại lỗi đã hẹn và đúng thông báo mong đợi.

## 5. Một bản viết sai thứ tự kiểm tra và dòng bắt được nó

- **Bản viết sai thứ tự**: kiểm tra `qty_text` (hoặc gọi `int(qty_text)`) **trước** khi kiểm tra định dạng mã hàng `code`:
  ```python
  # Sai thứ tự: kiểm tra số lượng trước mã hàng
  if not (qty_text.isascii() and qty_text.isdigit()):
      raise ValueError(MESSAGES[2])
  if len(code) != 4 or code[:2] != "SP" or not code[2:].isdigit():
      raise ValueError(MESSAGES[1])
  ```
- **Dòng trong `ERROR_CASES` bắt được lỗi này**: dòng `("AB01;x;y", "mã hàng không hợp lệ")` — bản sai thứ tự sẽ báo nhầm `"số lượng phải là số nguyên"` thay vì `"mã hàng không hợp lệ"`, nên `check_error_table(ERROR_CASES)` trả về dòng thứ `5` không đạt.
