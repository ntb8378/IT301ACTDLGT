    # PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

    - **Họ tên:** *Nguyễn Hoàng Thành*
    - **Lớp:** *CNTT5*
    - **Link repository:** *(Điền link repository GitHub sau khi push)*
    - **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD64 Family 25 Model 117 Stepping 2 (AuthenticAMD), Windows 10, Python 3.11.3

    ## 1. Lựa chọn cấu trúc dữ liệu

    | Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
    |---|---|---|---|---|
    | Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` O(1), `dequeue` O(1), `size` O(1), kiểm tra trùng O(n) | Thao tác thêm cuối và lấy đầu đều O(1), không phải dịch chuyển phần tử như mảng động; đáp ứng ràng buộc C-02 tự cài bằng `Node`. | `list` dùng `pop(0)` tốn O(n) mỗi lần gọi xe vì phải dịch toàn bộ phần tử còn lại. |
    | Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` riêng biệt + biến đếm `_lien_tiep` | `goi_xe` O(1) (`dequeue` từ 1 trong 2 hàng và cập nhật `_lien_tiep`) | Tách 2 mức ưu tiên thành 2 hàng FIFO giúp giữ đúng thứ tự đến trong từng nhóm và kiểm soát chống bỏ quên xe thường (tối đa 3 xe ưu tiên liên tiếp) trong O(1). | Một hàng duy nhất hoặc heap/priority queue: khó giữ luật luân phiên 3:1 đơn giản và tốn O(log n) hoặc O(n) khi tìm xe thường. |
    | Xe rời hàng chờ (FR-07) | Duyệt tuyến tính `LinkedQueue.roi_hang` | `roi_hang` O(n) | Tìm nút đầu tiên khớp biển số rồi nối lại `prev.next = current.next` (cập nhật `head`, `tail`, `_size`), không cần thêm bộ nhớ phụ và tuân thủ C-03 không dùng `dict`/`set`. | Dùng `dict` ánh xạ biển số → Node để xoá O(1) bị loại vì vi phạm ràng buộc C-03. |
    | Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` O(1); `dat_lich`/`huy_lich` O(n); `hoan_tac`/`lam_lai` thao tác huỷ O(n) | Cơ chế Undo/Redo có bản chất LIFO (thao tác gần nhất hoàn tác trước) nên 2 ngăn xếp `_lich_su` và `_lam_lai` là tự nhiên nhất; `ds_lich` giữ thứ tự lượt và hỗ trợ chèn lại đúng `vi_tri`. | Lưu bản sao toàn bộ `ds_lich` sau mỗi bước (snapshot): tốn bộ nhớ O(m·n) và thời gian sao chép O(n) cho mọi thao tác. |
    | Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1) | Tự động loại bỏ phần tử cũ nhất ở đầu khi vượt quá 5 phần tử trong O(1) và giữ nguyên thứ tự cũ trước – mới sau. | `list` cắt lát hoặc `pop(0)` khi vượt quá 5: phải tự kiểm tra độ dài và dịch phần tử mỗi lần thêm. |
    | Tính tiền theo bậc (FR-08) | Danh sách tuple `BANG_GIA` + đệ quy theo từng bậc | `tien_sac` O(k) với k là số bậc giá (thường rất nhỏ, k = 3) | Bài toán chia tự nhiên theo cấu trúc bậc thang: xử lý bậc đầu rồi gọi đệ quy cho phần kWh dư với phần bảng giá còn lại, tổng quát cho mọi bảng giá và đúng yêu cầu không dùng vòng lặp. | Câu lệnh `if/elif` cứng theo 3 mức giá: không dùng lại được cho bảng giá tuỳ biến truyền qua tham số `bang_gia`. |

    ## 2. Độ phức tạp các phương thức

    | Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
    |---|---|---|
    | LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới, nối vào `self.tail` và tăng `self._size` mà không duyệt hàng. |
    | LinkedQueue.dequeue | O(1) | Chỉ lấy `self.head.value`, dời `self.head` sang nút kế tiếp và cập nhật `tail` nếu hàng rỗng. |
    | LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ n nút trong hàng khi phần tử ở cuối hoặc không tồn tại. |
    | LichSac.huy_lich | O(n) | Phải tìm chỉ số của biển số trong `ds_lich` (O(n)) và xoá phần tử đó bằng `pop(vi_tri)` làm dịch các phần tử sau nó (O(n)). |
    | LichSac.hoan_tac (thao tác huỷ) | O(n) | Pop khỏi `_lich_su` tốn O(1) nhưng `ds_lich.insert(vi_tri, bien_so)` có thể phải dịch tới n phần tử sang phải khi `vi_tri = 0`. |
    | TramSac.xe_den | O(n) | Phải duyệt hai hàng chờ để kiểm tra trùng biển số trước khi `enqueue` O(1) (ràng buộc không dùng `dict`/`set`). |
    | TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, so sánh `_lien_tiep`, gọi `dequeue()` O(1) và `gan_day.append()` O(1). |

    ## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

    ```text
    n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
    20000 | 48.1 | 8.7 | 3.3
    40000 | 185.8 | 16.1 | 2.4
    80000 | 867.8 | 55.3 | 5.6
    ```

    Nhận xét: Khi `n` gấp đôi (20.000 → 40.000 → 80.000), thời gian của `list.pop(0)` tăng xấp xỉ 4 lần mỗi bước (48,1 ms → 185,8 ms → 867,8 ms) vì mỗi lần `pop(0)` tốn O(n) nên lấy hết `n` phần tử có độ phức tạp O(n²). Trong khi đó, `LinkedQueue` và `deque` đều có độ phức tạp O(n) nên thời gian tăng gần tuyến tính (xấp xỉ ~2 lần khi `n` gấp đôi, có dao động nhỏ do cơ chế cấp phát/thu gom rác bộ nhớ của Python với các đối tượng `Node`). `deque` nhanh hơn `LinkedQueue` rõ rệt vì được cài đặt bằng ngôn ngữ C và lưu theo khối bộ nhớ liền kề, tránh chi phí tạo/huỷ từng đối tượng `Node` trong Python. Kết luận: trong thực tế sản xuất cho VoltGo nên dùng `collections.deque` (hiệu năng cao nhất, O(1) cho cả hai đầu), còn `LinkedQueue` phù hợp cho mục tiêu học tập hiểu rõ cơ chế hàng đợi liên kết O(1) và hoàn toàn vượt trội so với `list.pop(0)`.

    ## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

    | Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
    |---|---|---|---|
    | ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên sạc đúng một lần và cộng dồn `phien["kwh"]`, không làm thay đổi danh sách đầu vào; trả về 0 khi danh sách rỗng. |
    | ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` gây ra hai lỗi nghiêm trọng: (1) sửa trực tiếp danh sách đầu vào trái yêu cầu, (2) khi có hai phiên `"xong"` đứng liền kề nhau sẽ bỏ sót phần tử thứ hai do chỉ số dịch trái; đồng thời mỗi `remove()` tốn O(n) nên tổng là O(n²). |
    | ai_dem_luot | Đúng kết quả nhưng kém hiệu năng | O(n²) | Cho kết quả đúng định dạng và giữ thứ tự xuất hiện đầu tiên, nhưng với mỗi biển số lại tạo list tạm `[cap[0] for cap in ket_qua]` để kiểm tra trùng O(k) và gọi `ds_bien_so.count(bs)` tốn O(n), dẫn đến độ phức tạp O(n²) rất chậm khi `n` lớn. |
