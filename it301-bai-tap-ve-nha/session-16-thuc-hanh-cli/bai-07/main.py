"""Chương trình menu dòng lệnh lịch hẹn khám Vinmec. Chạy: python main.py"""
from lich_hen import make_schedule, switch, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Xem lịch hẹn")
    print("2. Thêm lịch hẹn")
    print("3. Gọi bệnh nhân tiếp theo")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    schedule = make_schedule()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            snap = schedule.snapshot()
            if not snap:
                print("Không còn lịch hẹn")
            else:
                for idx, (time_text, code) in enumerate(snap, 1):
                    print(f"{idx}. {time_text} | {code}")

        elif choice == "2":
            code = input("Mã hẹn: ")
            time_text = input("Giờ khám (HH:MM): ")
            try:
                pos = schedule.add(code, time_text)
                print(f"Đã thêm, đứng thứ {pos} trong lịch")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                time_text, code = schedule.pop_next()
                print(f"Mời bệnh nhân {code} (hẹn {time_text})")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("1. Giải pháp 1 (thêm cuối rồi xếp lại cả lịch)")
            print("2. Giải pháp 2 (chèn đúng vị trí)")
            which = input("Chọn giải pháp (1-2): ").strip()
            try:
                schedule = switch(schedule, which)
                print(f"Đang dùng giải pháp {which}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in benchmark():
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")

        elif choice == "6":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
