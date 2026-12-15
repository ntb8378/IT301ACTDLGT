# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity AI | *(Dán link/mô tả phiên làm việc của bạn)* | Triển khai và kiểm thử Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py`) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` → `35`; `[]` → `0` | Thuật toán ngắn gọn, đúng yêu cầu, chạy O(n) và không sửa danh sách đầu vào. |
| ai_bo_phien_xong | Sửa | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` → `ai_bo_phien_xong` trả sai `["51K-222.22", "51K-333.33"]` và làm thay đổi list gốc | Xoá phần tử ngay trên list đang duyệt làm bỏ sót phiên `"xong"` đứng liền kề, vi phạm yêu cầu không sửa `ds_phien` và có độ phức tạp O(n²). Đã viết lại `bo_phien_xong` bằng list comprehension trả về list mới, chạy O(n). |
| ai_dem_luot | Loại bỏ (hoặc chỉ dùng cho tập nhỏ, cần thay bằng bảng băm khi bỏ ràng buộc C-03) | Danh sách 10.000 biển số khác nhau khiến hàm tốn ~10⁸ phép so sánh (O(n²)) do lặp `count()` và dựng list tạm trong vòng lặp | Tuy kết quả đúng cho dữ liệu nhỏ, thuật toán O(n²) không mở rộng được cho báo cáo cuối ngày nhiều lượt sạc; trong hệ thống thật nên thay bằng một lần duyệt với `dict`/`Counter` O(n). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Các trường hợp biên đã dùng để kiểm chứng mã Phần 2:
- **Kiểm tra dữ liệu `pin_text` trong `TramSac.xe_den`**: thử các giá trị biên `"0"`, `"19"` (vào hàng ưu tiên), `"20"`, `"100"` (vào hàng thường) và các dữ liệu lỗi `"-1"`, `"101"`, `"12.5"`, `"abc"`, `""`, `True` (vì trong Python `isinstance(True, int)` là `True` nên đã bổ sung kiểm tra loại trừ `bool`) → đều báo đúng `ValueError("Pin phải là số nguyên từ 0 đến 100")`.
- **Kiểm tra luật gọi xe luân phiên 3:1 trong `TramSac.goi_xe`**: cho 5 xe ưu tiên `U1–U5` và 2 xe thường `T1, T2`, kiểm tra thứ tự gọi đúng là `U1, U2, U3, T1, U4, U5, T2` và `gan_day` chỉ giữ đúng 5 xe cuối `U3, T1, U4, U5, T2`.
- **Kiểm tra hiển thị `Lịch sạc:` ở chức năng 5–8 trong `main.py`**: xác minh khi chức năng 5 báo `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"` thì không in dòng `Lịch sạc:`, còn chức năng 6 khi báo `"Lỗi: Không có lịch của xe này"` vẫn in `Lịch sạc:` theo đúng mục 3.2 của SRS.
- **Kiểm tra toàn bộ kịch bản menu dài có nhiều dữ liệu sai**: nhập chuỗi rỗng, chữ, số âm, kWh = 0 / 201, hoàn tác/làm lại khi rỗng → chương trình không phát sinh `Traceback` và chỉ thoát khi chọn `0`.
