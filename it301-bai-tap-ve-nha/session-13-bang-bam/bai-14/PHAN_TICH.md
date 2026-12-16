
# Phân tích và thiết kế: ghép chuyến đi chung

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `match_v1` | `requests`: `list` các bộ `(mã_khách, điểm_đón, điểm_đến)` (`tuple[str, str, str]`) | `(pairs, waiting)`: `pairs` là `list[tuple[str, str]]` theo thứ tự ghép, `waiting` là `list[str]` theo thứ tự đặt | Bẫy 1 (chiều ngược): không ghép; Bẫy 2 (hoa/thường, khoảng trắng): `route_of` chuẩn hóa nên ghép đúng; Bẫy 3 (tự ghép): bỏ qua yêu cầu trùng khách trên tuyến; Bẫy 4 (rỗng): `([], [])` |
| `match_v2` | `requests`: `list[tuple[str, str, str]]` | `(pairs, waiting)` giống hệt `match_v1` | Xử lý hệt `match_v1`, đồng thời đạt Bẫy 5 (100.000 yêu cầu / 50.000 tuyến xong trong ≤ 1 giây) |
| `match_lines` | `requests`: `list[tuple[str, str, str]]` | `list[str]` gồm các dòng `"Ghép <A> + <B>"` và dòng cuối `"Còn chờ: <ds>"` | Bẫy 4 (rỗng hoặc không ai chờ): dòng cuối là `"Còn chờ: không có"` (khi không ghép được ai và không ai chờ thì trả `["Còn chờ: không có"]`) |

## 2. Giải pháp 1

Ý tưởng: Lưu các khách đang chờ trong một `list` các cặp `(mã_khách, tuyến)` theo đúng thứ tự đặt. Với mỗi yêu cầu mới, duyệt tuần tự danh sách chờ từ đầu đến cuối để tìm tuyến trùng; nếu gặp người chờ khác mã thì ghép cặp và xóa khỏi danh sách, nếu trùng mã thì bỏ qua, nếu không gặp thì thêm vào cuối danh sách.

Minh họa trên ví dụ ở mục 1:
- `KH01` đặt `MỸ ĐÌNH → NỘI BÀI`: danh sách chờ rỗng nên thêm `(KH01, MỸ ĐÌNH→NỘI BÀI)`.
- `KH03` đặt `mỹ đình  → nội bài`: `route_of` chuẩn hóa thành `("MỸ ĐÌNH", "NỘI BÀI")`, duyệt danh sách gặp `KH01` cùng tuyến, ghép `(KH01, KH03)` và xóa `KH01` khỏi danh sách chờ.
- `KH04` đặt `NỘI BÀI → MỸ ĐÌNH`: khác chiều với `("MỸ ĐÌNH", "NỘI BÀI")` nên không ghép, thêm `KH04` vào danh sách chờ.

Mã giả:
```text
hàm match_v1(requests):
    pairs <- []
    waiting_entries <- []
    với mỗi (khách, đón, đến) trong requests:
        tuyến <- route_of(đón, đến)
        tìm chỉ số idx đầu tiên trong waiting_entries có waiting_route == tuyến
        nếu tìm thấy:
            khách_chờ <- waiting_entries[idx].khách
            nếu khách_chờ != khách:
                thêm (khách_chờ, khách) vào pairs
                xóa phần tử tại idx khỏi waiting_entries
        ngược lại:
            thêm (khách, tuyến) vào waiting_entries
    trả (pairs, [khách trong waiting_entries])
```

## 3. Giải pháp 2

Ý tưởng: Dùng bảng băm `dict` (`waiting_by_route`) ánh xạ `tuyến -> mã_khách` đang chờ trên tuyến đó (vì mỗi tuyến tại một thời điểm có tối đa một người chờ). Python 3.7+ bảo toàn thứ tự chèn của `dict`, nên khi xóa tuyến đã ghép bằng `pop` và thêm tuyến mới vào cuối, `list(waiting_by_route.values())` giữ nguyên thứ tự đặt ban đầu với chi phí tra cứu trung bình $O(1)$.

Minh họa trên ví dụ ở mục 1:
- `KH01` đặt `MỸ ĐÌNH → NỘI BÀI`: bảng `waiting_by_route[("MỸ ĐÌNH", "NỘI BÀI")] = "KH01"`.
- `KH03` đặt `mỹ đình  → nội bài`: tra thẳng `waiting_by_route.get(("MỸ ĐÌNH", "NỘI BÀI"))` ra `"KH01"` trong $O(1)$, ghép `(KH01, KH03)` và `pop` tuyến khỏi `dict`.
- `KH04` đặt `NỘI BÀI → MỸ ĐÌNH`: khóa `("NỘI BÀI", "MỸ ĐÌNH")` không có trong `dict` nên thêm `waiting_by_route[("NỘI BÀI", "MỸ ĐÌNH")] = "KH04"`.

Mã giả:
```text
hàm match_v2(requests):
    pairs <- []
    waiting_by_route <- {}
    với mỗi (khách, đón, đến) trong requests:
        tuyến <- route_of(đón, đến)
        khách_chờ <- waiting_by_route.get(tuyến)
        nếu khách_chờ != None:
            nếu khách_chờ != khách:
                thêm (khách_chờ, khách) vào pairs
                waiting_by_route.pop(tuyến)
        ngược lại:
            waiting_by_route[tuyến] = khách
    trả (pairs, list(waiting_by_route.values()))
```

## 4. Đo thời gian và số thao tác

Đo trên $n$ yêu cầu ở $n$ tuyến khác nhau (trường hợp xấu nhất: không có ai được ghép, hàng chờ dài tối đa $n$):

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 2.000 | 0.300974 | 0.001786 | 1.999.000 | 2.000 |
| 4.000 | 1.283597 | 0.002863 | 7.998.000 | 4.000 |
| 8.000 | 5.196039 | 0.006000 | 31.996.000 | 8.000 |

Phiên bản Python và máy đo: Python 3.14.5, Windows 11 (`Windows-11-10.0.26300-SP0 AMD64`).

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ xấu nhất (khi nhiều tuyến cùng chờ) | $O(n)$ trung bình |
| Bộ nhớ phụ (Big-O) | $O(n)$ | $O(n)$ |
| Kết quả đo | Tăng bậc hai (~0,30s → ~1,28s → ~5,20s khi $n$ gấp đôi) | Tăng tuyến tính (~0,0018s → ~0,0029s → ~0,0060s) |
| Dễ đọc, dễ bảo trì | Trung bình (phải quản lý chỉ số `idx` và `pop(idx)`) | Cao (ngắn gọn, rõ ràng nhờ tra cứu trực tiếp theo khóa tuyến) |
| Phù hợp với bối cảnh | Không phù hợp giờ cao điểm (100.000 yêu cầu sẽ mất hàng phút) | Rất phù hợp (100.000 yêu cầu xử lý trong phần nhỏ của giây) |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (`match_v2`)** cho `match_lines` vì giờ cao điểm sân bay có khoảng 100.000 yêu cầu trên hàng chục nghìn tuyến khác nhau; giải pháp 1 tốn $O(n^2)$ (đã mất 5,20s chỉ với 8.000 yêu cầu), còn giải pháp 2 đạt $O(n)$ trung bình, giữ nguyên thứ tự chờ, gọn hơn và đáp ứng ngưỡng dưới 1 giây cho 100.000 yêu cầu.

## 6. Chạy tay

Ký hiệu viết tắt tuyến: `MĐ-NB` = `("MỸ ĐÌNH", "NỘI BÀI")`, `HK-NB` = `("HOÀN KIẾM", "NỘI BÀI")`, `NB-MĐ` = `("NỘI BÀI", "MỸ ĐÌNH")`, `CG-HĐ` = `("CẦU GIẤY", "HÀ ĐÔNG")`.

| Yêu cầu | Giải pháp 1 (hàng chờ) | Giải pháp 2 (hàng chờ) | Cặp đã ghép |
|---|---|---|---|
| 1. `("KH01", "Mỹ Đình", "Nội Bài")` | `[(KH01, MĐ-NB)]` (0 so sánh) | `{MĐ-NB: KH01}` (1 tra cứu) | `[]` |
| 2. `("KH02", "Hoàn Kiếm", "Nội Bài")` | `[(KH01, MĐ-NB), (KH02, HK-NB)]` (1 so sánh) | `{MĐ-NB: KH01, HK-NB: KH02}` (1 tra cứu) | `[]` |
| 3. `("KH03", "mỹ đình ", "nội bài")` | `[(KH02, HK-NB)]` (1 so sánh) | `{HK-NB: KH02}` (1 tra cứu) | `[(KH01, KH03)]` |
| 4. `("KH04", "Nội Bài", "Mỹ Đình")` | `[(KH02, HK-NB), (KH04, NB-MĐ)]` (1 so sánh) | `{HK-NB: KH02, NB-MĐ: KH04}` (1 tra cứu) | `[(KH01, KH03)]` |
| 5. `("KH05", "Hoàn Kiếm", "Nội Bài")` | `[(KH04, NB-MĐ)]` (1 so sánh) | `{NB-MĐ: KH04}` (1 tra cứu) | `[(KH01, KH03), (KH02, KH05)]` |
| 6. `("KH06", "Mỹ Đình", "Nội Bài")` | `[(KH04, NB-MĐ), (KH06, MĐ-NB)]` (1 so sánh) | `{NB-MĐ: KH04, MĐ-NB: KH06}` (1 tra cứu) | `[(KH01, KH03), (KH02, KH05)]` |
| 7. `("KH06", "Mỹ Đình", "Nội Bài")` | `[(KH04, NB-MĐ), (KH06, MĐ-NB)]` (2 so sánh, trùng → bỏ qua) | `{NB-MĐ: KH04, MĐ-NB: KH06}` (1 tra cứu, trùng → bỏ qua) | `[(KH01, KH03), (KH02, KH05)]` |
| 8. `("KH07", "Cầu Giấy", "Hà Đông")` | `[(KH04, NB-MĐ), (KH06, MĐ-NB), (KH07, CG-HĐ)]` (2 so sánh) | `{NB-MĐ: KH04, MĐ-NB: KH06, CG-HĐ: KH07}` (1 tra cứu) | `[(KH01, KH03), (KH02, KH05)]` |

Số phép so sánh: giải pháp 1 tốn 9 phép so sánh tuyến (`0 + 1 + 1 + 1 + 1 + 1 + 2 + 2`), giải pháp 2 tốn 8 lần tra cứu bảng băm `dict.get(route)` (mỗi yêu cầu 1 lần $O(1)$ trung bình).
