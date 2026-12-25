"""Chương trình menu dòng lệnh tra bưu gửi VNPost. Chạy: python main.py"""
from buu_gui import Tracker, make_codes, check_code, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNPOST - TRA BƯU GỬI EMS =====")
    print("1. Xem bưu gửi trong kho")
    print("2. Nhận bưu gửi")
    print("3. Phát xong bưu gửi")
    print("4. Kiểm tra hàng loạt")
    print("5. Đo so sánh list và set")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tracker = Tracker(make_codes())

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            for idx, code in enumerate(tracker.codes):
                print(f"{idx}. {code}")

        elif choice == "2":
            text = input("Số hiệu: ")
            try:
                code, pos = tracker.add(text)
                print(f"Đã nhận {code} ở vị trí {pos}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            text = input("Số hiệu: ")
            try:
                code = tracker.deliver(text)
                print(f"Đã phát {code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            text = input("Nhập các số hiệu: ")
            try:
                found, missing = tracker.batch(text)
                total = len(found) + len(missing)
                print(f"Có {len(found)}/{total} số hiệu trong kho")
                if missing:
                    print(f"Không có: {', '.join(missing)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("n | list nhị phân (ms) | set (ms) | list (KB) | set (KB)")
            for n, ms_list, ms_set, kb_list, kb_set in benchmark():
                print(f"{n} | {ms_list:.1f} | {ms_set:.1f} | {kb_list} | {kb_set}")

        elif choice == "6":
            print(f"Kho còn {len(tracker.codes)} bưu gửi. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
