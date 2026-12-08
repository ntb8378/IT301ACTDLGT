# Bản tham khảo có hỗ trợ AI.
"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for i, text in enumerate(latest(feed, input("Số thông báo: ")), 1):
                    print(f"{i}. {text}")
            elif choice == "2":
                push(feed, input("Nội dung: "))
                print(f"Đã thêm. Có {feed.size} thông báo.")
            elif choice == "3":
                print(notice_at(feed, input("Thứ tự: ")))
            elif choice == "4":
                print("1. Đo thêm vào đầu")
                print("2. Đo đọc theo vị trí")
                mode = input("Chọn phép đo: ").strip()
                if mode not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue
                rows = bench_front(FRONT_SIZES) if mode == "1" else bench_index(INDEX_SIZES)
                print("n | list (ms) | danh sách liên kết (ms)")
                for n, array_ms, linked_ms in rows:
                    print(f"{n} | {array_ms:.3f} | {linked_ms:.3f}")
            elif choice == "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
