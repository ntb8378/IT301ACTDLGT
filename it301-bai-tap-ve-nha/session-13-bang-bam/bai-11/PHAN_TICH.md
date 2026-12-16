
# Phân tích và thiết kế: thiết bị dùng chung

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `shared_devices` | `logins`: `list` các bộ `(mã_tài_khoản, mã_thiết_bị)` (`tuple[str, str]`); `limit`: `int` (từ 2 trở lên) | `dict[str, list[str]]` ánh xạ mã thiết bị (đã chuẩn hóa) sang `list` mã tài khoản khác nhau theo thứ tự gặp lần đầu, chỉ gồm thiết bị có ít nhất `limit` tài khoản | Bẫy 1 (đăng nhập lại): bỏ qua lần lặp; Bẫy 2 (viết khác kiểu): chuẩn hóa `.strip().upper()` nên gộp chung; Bẫy 4 (`limit < 2`): ném `ValueError("Ngưỡng phải từ 2 trở lên")`, `logins` rỗng trả `{}`; Bẫy 5 (400.000 lượt / 50.000 thiết bị): xong trong O(n) |
| `suspicious_accounts` | `logins`: `list[tuple[str, str]]`; `limit`: `int` (≥ 2) | `list[str]` chứa các mã tài khoản trên những thiết bị đáng ngờ, không trùng, giữ thứ tự xuất hiện đầu tiên trong `shared_devices` | Bẫy 3 (1 tài khoản trên ≥ 2 thiết bị đáng ngờ): chỉ xuất hiện 1 lần; Bẫy 4 (`limit < 2`): ném `ValueError`, `logins` rỗng trả `[]` |
| `alert_lines` | `logins`: `list[tuple[str, str]]`; `limit`: `int` (≥ 2) | `list[str]`, mỗi dòng dạng `"Thiết bị <MÃ>: <k> tài khoản (<danh_sách>)"` | Bẫy 4 (`limit < 2`): ném `ValueError`; không có thiết bị nào đạt ngưỡng hoặc `logins` rỗng: trả `["Không có thiết bị đáng ngờ"]` |

## 2. Chạy tay shared_devices(logins, 3)

Nhật ký kịch bản (`limit = 3`):
`[("KH001", "dev-a1"), ("KH002", "DEV-B7"), ("KH003", "DEV-A1"), ("KH001", "DEV-A1"), ("KH004", "DEV-A1 "), ("KH005", "DEV-C3"), ("KH002", "DEV-C3"), ("kh006", "DEV-B7"), ("KH005", "DEV-B7")]`

| Lượt | Cặp đã gặp (`seen_pairs`) | Tài khoản theo thiết bị (`accounts_by_device`) |
|---|---|---|
| 1: `("KH001", "dev-a1")` | `{("KH001", "DEV-A1")}` | `{"DEV-A1": ["KH001"]}` |
| 2: `("KH002", "DEV-B7")` | `{("KH001", "DEV-A1"), ("KH002", "DEV-B7")}` | `{"DEV-A1": ["KH001"], "DEV-B7": ["KH002"]}` |
| 3: `("KH003", "DEV-A1")` | `{..., ("KH003", "DEV-A1")}` | `{"DEV-A1": ["KH001", "KH003"], "DEV-B7": ["KH002"]}` |
| 4: `("KH001", "DEV-A1")` | Đã có `("KH001", "DEV-A1")` → bỏ qua (không đổi) | `{"DEV-A1": ["KH001", "KH003"], "DEV-B7": ["KH002"]}` |
| 5: `("KH004", "DEV-A1 ")` | `{..., ("KH004", "DEV-A1")}` | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002"]}` |
| 6: `("KH005", "DEV-C3")` | `{..., ("KH005", "DEV-C3")}` | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002"], "DEV-C3": ["KH005"]}` |
| 7: `("KH002", "DEV-C3")` | `{..., ("KH002", "DEV-C3")}` | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002"], "DEV-C3": ["KH005", "KH002"]}` |
| 8: `("kh006", "DEV-B7")` | `{..., ("KH006", "DEV-B7")}` | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002", "KH006"], "DEV-C3": ["KH005", "KH002"]}` |
| 9: `("KH005", "DEV-B7")` | `{..., ("KH005", "DEV-B7")}` | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002", "KH006", "KH005"], "DEV-C3": ["KH005", "KH002"]}` |

Lọc các thiết bị có số tài khoản ≥ 3 (`DEV-C3` chỉ có 2 tài khoản nên bị loại), kết quả cuối cùng:
`{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002", "KH006", "KH005"]}`.

## 3. Khóa tuple và kiểm tra đăng nhập lại

- Dùng `set` lưu các cặp `(norm_account, norm_device)` (với `norm_account = account.strip().upper()`, `norm_device = device.strip().upper()`). Nhờ bảng băm của `set`, kiểm tra `pair in seen_pairs` chỉ tốn trung bình O(1).
- Khóa phải là `tuple` `(norm_account, norm_device)` thay vì `list` `[norm_account, norm_device]` vì `tuple` chứa các chuỗi là **bất biến (immutable)** và **băm được (hashable)**, trong khi `list` là kiểu **khả biến (mutable)** nên không có hàm băm (`__hash__ = None`) và sẽ ném `TypeError: unhashable type: 'list'` khi đưa vào `set`.

## 4. So sánh list và set các cặp

Với một thiết bị đã ghi nhận $m$ tài khoản khác nhau:
- **Cách 1 — `account in accounts_of[device]` trên `list`**: phải duyệt tuần tự các phần tử trong `list` cho đến khi tìm thấy hoặc hết danh sách, tốn $O(m)$ trong trường hợp xấu nhất (tài khoản mới hoặc nằm cuối danh sách). Nếu có $n$ lượt đăng nhập cùng rơi vào một thiết bị nhiều tài khoản, tổng chi phí có thể lên tới $O(n \cdot m)$.
- **Cách 2 — tra trên `set` các cặp `(account, device)`**: tính giá trị băm của tuple rồi truy cập thẳng vào bucket tương ứng, chi phí trung bình $O(1)$ không phụ thuộc vào $m$. Nếu giữ thêm dict `accounts_by_device` để bảo toàn thứ tự danh sách trả về, ta vẫn có chi phí tra trùng $O(1)$ trung bình trên mỗi lượt.

## 5. Vị trí kiểm tra limit

Kiểm tra `limit < 2` (và đúng kiểu số nguyên) phải đặt ở **ngay đầu hàm `shared_devices`** (trước vòng lặp duyệt `logins`) vì:
1. Nếu `limit` không hợp lệ (như `1`, `0`, `-3`), hàm thất bại nhanh (fail-fast) mà không tốn công xử lý hàng trăm nghìn dòng nhật ký rồi mới báo lỗi.
2. Kể cả khi `logins` rỗng (`[]`), ngưỡng không hợp lệ vẫn phải bị từ chối với `ValueError("Ngưỡng phải từ 2 trở lên")` thay vì âm thầm trả về `{}` hoặc `[]`.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `shared_devices(LOGINS, 3)` (kịch bản mẫu, Bẫy 1 & 2) | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002", "KH006", "KH005"]}` | `{"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002", "KH006", "KH005"]}` |
| `shared_devices([("KH1", "D"), ("KH1", "D"), ("KH1", "d "), ("KH2", "D")], 3)` (Bẫy 1 & 2) | `{}` | `{}` |
| `suspicious_accounts(LOGINS, 2)` (Bẫy 3: `KH002`, `KH005` ở cả `DEV-B7` và `DEV-C3`) | `["KH001", "KH003", "KH004", "KH002", "KH006", "KH005"]` | `["KH001", "KH003", "KH004", "KH002", "KH006", "KH005"]` |
| `shared_devices(LOGINS, 1)` / `limit = 0, -3` (Bẫy 4) | Ném `ValueError("Ngưỡng phải từ 2 trở lên")` | `Ngưỡng phải từ 2 trở lên` |
| `alert_lines([], 2)` và `alert_lines(LOGINS, 9)` (Bẫy 4) | `["Không có thiết bị đáng ngờ"]` | `["Không có thiết bị đáng ngờ"]` |
| 400.000 lượt đăng nhập trên 50.000 thiết bị với `limit = 4` (Bẫy 5) | Xong trong ≤ 3 giây, trả 50.000 thiết bị | Đạt trong bộ test (6/6 test pass trong 0.89s) |

## 7. Độ phức tạp

Gọi $n$ là số lượt đăng nhập trong `logins`, $u \le n$ là số cặp `(tài_khoản, thiết_bị)` duy nhất, $d \le u$ là số thiết bị khác nhau, và $k$ là tổng số tài khoản xuất hiện trong kết quả `shared_devices`.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `shared_devices(logins, limit)` | $O(n)$ trung bình — mỗi lượt chuẩn hóa chuỗi $O(1)$ (độ dài mã ngắn cố định), tra/thêm `set` và `dict` trung bình $O(1)$; bước lọc cuối duyệt $d \le n$ thiết bị | $O(u)$ — lưu tối đa $u$ cặp trong `seen_pairs` và tổng cộng $u$ mã tài khoản qua các list của `accounts_by_device` (cùng $d$ khóa thiết bị) |
| `suspicious_accounts(logins, limit)` | $O(n)$ trung bình — gọi `shared_devices` mất $O(n)$, sau đó duyệt qua $k \le u \le n$ tài khoản trong dict kết quả với tra cứu `seen_accounts` trung bình $O(1)$ | $O(u)$ — từ bộ nhớ của `shared_devices` cộng thêm `seen_accounts` và `result` chứa tối đa $k \le u$ tài khoản |
| `alert_lines(logins, limit)` | $O(n)$ trung bình — gọi `shared_devices` mất $O(n)$, sau đó nối chuỗi cho mỗi thiết bị thỏa ngưỡng ($k \le n$ phần tử) | $O(u)$ — từ `shared_devices` và danh sách chuỗi cảnh báo trả về |
