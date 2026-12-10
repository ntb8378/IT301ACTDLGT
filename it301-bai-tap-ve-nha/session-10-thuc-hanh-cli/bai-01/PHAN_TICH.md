# Soạn tin nhắn Zalo
Menu khởi tạo bản nháp bằng ba thao tác gõ để có thể hoàn tác về tin rỗng. Xem tin không cần đầu vào, trả nội dung ghép bằng dấu cách hoặc (trống). Gõ nhận một từ có 1–20 ký tự sau khi bỏ khoảng trắng hai đầu, kiểm tra không có khoảng trắng bên trong, rồi trả từ vừa gõ. Xóa trả từ cuối hoặc báo lỗi nếu nháp trống. Hai thao tác hợp lệ ghi (loại, từ) lên Undo và xóa Redo. Dữ liệu sai giữ nguyên lịch sử.

Undo lấy phần tử đỉnh Undo, đảo thao tác trên words rồi đẩy sang Redo. Redo lấy phần tử đỉnh Redo, thực hiện lại thao tác rồi đẩy về Undo. Cả hai trả cặp thao tác và báo lỗi nếu ngăn nguồn rỗng. Menu in kết quả, báo lỗi nếu nhập sai và thoát khi chọn 6.

    Ký hiệu G(t) là gõ, X(t) là xóa. Đỉnh ở bên phải.
    Bước       Nội dung        Undo                               Redo
    Ban đầu    Chào anh Hùng   G(Chào), G(anh), G(Hùng)            []
    Xem        Chào anh Hùng   G(Chào), G(anh), G(Hùng)            []
    Xóa        Chào anh        G(Chào), G(anh), G(Hùng), X(Hùng)   []
    Gõ Lan     Chào anh Lan    G(Chào), G(anh), G(Hùng), X(Hùng), G(Lan) []
    Undo       Chào anh        G(Chào), G(anh), G(Hùng), X(Hùng)   G(Lan)
    Undo       Chào anh Hùng   G(Chào), G(anh), G(Hùng)            G(Lan), X(Hùng)
    Redo       Chào anh        G(Chào), G(anh), G(Hùng), X(Hùng)   G(Lan)
    Gõ ơi      Chào anh ơi     G(Chào), G(anh), G(Hùng), X(Hùng), G(ơi) []

Đỉnh ở cuối list cho push và pop chi phí khấu hao O(1). Nếu đặt đỉnh ở đầu, insert(0) và pop(0) dịch các mục còn lại nên O(n). peek đọc cuối O(1) và không đổi size. Khi rỗng, peek và pop báo IndexError theo đề. Bộ kiểm tra đạt 4/4.
