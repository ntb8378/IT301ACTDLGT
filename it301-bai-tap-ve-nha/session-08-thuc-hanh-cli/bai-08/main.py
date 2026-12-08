# Bản tham khảo có hỗ trợ AI.
"""Chương trình menu dòng lệnh quầy thu ngân Co.opmart. Chạy: python main.py"""
from quay_thu_ngan import make_store, join, serve, merge_v1, merge_v2, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "1":
                for i, lane in enumerate(store.lanes, 1):
                    print(f"Quầy {i}: {lane.to_text()}")
            elif choice == "2":
                lane = input("Quầy: ").strip()
                number = join(store, lane)
                print(f"Khách số {number} vào quầy {lane}.")
            elif choice == "3":
                print("1. Giải pháp 1")
                print("2. Giải pháp 2")
                mode = input("Chọn giải pháp: ").strip()
                if mode not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue
                merge = merge_v1 if mode == "1" else merge_v2
                print(f"Đã chuyển {merge(*store.lanes)} khách sang quầy 1.")
            elif choice == "4":
                lane = input("Quầy: ").strip()
                number = serve(store, lane)
                print(f"Quầy {lane} phục vụ khách số {number}.")
            elif choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, slow, fast in benchmark(SIZES):
                    print(f"{n} | {slow:.3f} | {fast:.3f}")
            elif choice == "6":
                print("Co.opmart cảm ơn quý khách!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
