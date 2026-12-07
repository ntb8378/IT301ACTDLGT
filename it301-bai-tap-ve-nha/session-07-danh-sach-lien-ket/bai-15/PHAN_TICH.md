# Phản biện mã lọc bài trùng
## Đối chiếu chạy thử

A, B và C đại diện cho ba mã bài. Mỗi kết quả ghi theo thứ tự (số bài bỏ, chuỗi còn lại, size, tail). Dấu ∅ ở cột tail nghĩa là None. Chuỗi trong bảng lược bỏ dấu kết thúc None. Cột cuối đã chạy trên cả hai hàm sửa.

| Dữ liệu | Dự đoán đúng | Mã mẫu chạy thực tế | Đúng? | Sau sửa, cả hai hàm |
|---|---|---|---|---|
| Rỗng | (0, rỗng, 0, ∅) | (0, rỗng, 0, ∅) | Có | (0, rỗng, 0, ∅) |
| A | (0, A, 1, A) | (0, A, 1, A) | Có | (0, A, 1, A) |
| ABC | (0, ABC, 3, C) | (0, ABC, 3, C) | Có | (0, ABC, 3, C) |
| ABAC | (1, ABC, 3, C) | (1, ABC, 4, C) | Không | (1, ABC, 3, C) |
| AAAB | (2, AB, 2, B) | (1, AAB, 4, B) | Không | (2, AB, 2, B) |
| AA | (1, A, 1, A) | AttributeError, còn A, size 2, tail vẫn ở nút A đã gỡ | Không | (1, A, 1, A) |
| AAA | (2, A, 1, A) | (1, AA, 3, A) | Không | (2, A, 1, A) |

## Chạy tay từng lỗi

- Bỏ sót bài trùng với A₁ → A₂ → A₃. current và runner cùng ở A₁. Xóa A₂ thì runner.next là A₃. Nếu dời runner sang A₃ ngay, vòng trong dừng vì A₃.next là None và A₃ chưa được so với A₁.
- Lỗi đọc thuộc tính với A₁ → A₂. Xóa A₂ làm runner.next bằng None. Dời runner sang None, rồi lần kiểm tra điều kiện sau đọc runner.next và gây AttributeError.
- Sai size với A₁ → A₂ → B. Bỏ A₂ và tăng removed lên 1. Danh sách còn hai nút nhưng size vẫn là 3 vì mã mẫu thiếu bước giảm size.
- Sai tail với A₁ → A₂. Ngay sau khi gỡ A₂, tail vẫn trỏ A₂ dù head chỉ đi tới A₁. Sau khi bắt lỗi, nếu thêm B bằng add_last thì nó nối sau A₂ và không xuất hiện khi duyệt từ head. Phải chuyển tail về A₁ khi gỡ nút cuối.

## Nhật ký thay đổi

Giữ hai vòng lặp và giá trị trả về removed của hàm đầu. Giữ phép nối tắt runner.next, vì nó gỡ nút tại chỗ. Chuyển bước dời runner vào nhánh không xóa, để nút vừa nối tới được xét ở vòng sau. Bổ sung giảm size và cập nhật tail mỗi khi gỡ nút cuối. Giữ nguyên Node và Playlist.

## Giải pháp hai

Duyệt từ head, lưu mã đã gặp vào set. Nếu mã mới, giữ nút và cập nhật previous. Nếu mã đã gặp, cho previous.next trỏ qua current và tăng removed. Sang nút kế tiếp ở cả hai nhánh. Sau khi duyệt, previous là nút cuối còn lại hoặc None. Cập nhật tail và trừ removed khỏi size.

| Tiêu chí | Hai vòng lặp | Một lượt với set |
|---|---|---|
| Thời gian | O(n²) xấu nhất | O(n) trung bình |
| Bộ nhớ phụ | O(1) | O(u) với u mã khác nhau |
| Lượt duyệt | Dò phần sau với từng mã được giữ | Xem mỗi nút đúng một lần |
| Dễ đọc | Cần theo dõi hai vòng và runner | Một vòng, cần theo dõi previous và tập mã |
| 100 / 10.000 bài | Hợp khi hàng nhỏ hoặc cần tiết kiệm bộ nhớ | Hợp khi hàng dài, cân nhắc chi phí set |

Chọn cách dùng set khi cần xử lý danh sách dài. Với 10.000 bài khác nhau, hàm hai vòng làm 10.000 × 9.999 / 2 = 49.995.000 lượt so sánh. Nhận xét O(n²) và O(1) bộ nhớ phụ của mã mẫu đúng về chi phí, nhưng ba test mẫu chưa kiểm tra bài trùng liền nhau, trùng cuối, size, tail và thao tác thêm sau khi xóa.
