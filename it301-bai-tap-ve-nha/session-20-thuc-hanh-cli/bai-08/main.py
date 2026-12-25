"""Chương trình menu dòng lệnh tính tốc độ bốc dỡ Gemadept. Chạy: python main.py"""
from toc_do_boc_do import make_ships, hours_needed, check_hours, choose, add_ship, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====")
    print("1. Xem hàng chờ cập bến")
    print("2. Thêm tàu")
    print("3. Chọn giải pháp")
    print("4. Tìm tốc độ nhỏ nhất")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ships = make_ships()
    which = "2"
    find = choose(which)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            for code, count in ships:
                print(f"{code} | {count} container")

        elif choice == "2":
            code = input("Mã tàu: ")
            count_text = input("Số container: ")
            try:
                added = add_ship(ships, code, count_text)
                print(f"Đã thêm {added}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            print("1. Thử lần lượt")
            print("2. Tìm nhị phân trên tốc độ")
            w = input("Chọn giải pháp (1-2): ").strip()
            try:
                find = choose(w)
                which = w
                print(f"Đang dùng giải pháp {which}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            h_text = input("Số giờ cho phép: ")
            try:
                hours = check_hours(h_text)
                speed, checks = find(ships, hours)
                for code, count in ships:
                    ship_hours = (count + speed - 1) // speed
                    print(f"{code} | {count} container | {ship_hours} giờ")
                total_hours = hours_needed(ships, speed)
                print(f"Tốc độ nhỏ nhất: {speed} container/giờ, tổng {total_hours}/{hours} giờ")
                print(f"Giải pháp {which}: {checks} lần kiểm tra")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2")
            for n, ms_v1, ms_v2, checks1, checks2 in benchmark():
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f} | {checks1} | {checks2}")

        elif choice == "6":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
