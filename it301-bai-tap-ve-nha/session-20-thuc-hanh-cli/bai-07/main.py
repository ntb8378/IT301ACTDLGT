"""Chương trình menu dòng lệnh ghép vé khứ hồi Bamboo Airways. Chạy: python main.py"""
from ve_khu_hoi import make_flights, money, check_budget, choose, many_budgets, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BAMBOO AIRWAYS - VÉ KHỨ HỒI TRONG NGÂN SÁCH =====")
    print("1. Xem chuyến bay")
    print("2. Chọn giải pháp")
    print("3. Tìm cặp vé cho một ngân sách")
    print("4. Tìm cho nhiều ngân sách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_pair(budget, pair):
    """Có sẵn. In kết quả cho một ngân sách."""
    if pair is None:
        print("%s: không có cặp vé nào" % money(budget))
    else:
        print("%s: %s + %s = %s" % (money(budget), pair[0], pair[1], money(pair[2])))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    outs, rets = make_flights()
    find = choose("2")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("Chiều đi:")
            for code, price in outs:
                print(f"{code} | {money(price)}")
            print("Chiều về:")
            for code, price in rets:
                print(f"{code} | {money(price)}")

        elif choice == "2":
            print("1. Thử mọi cặp")
            print("2. Xếp chiều về + tìm nhị phân")
            which = input("Chọn giải pháp (1-2): ").strip()
            try:
                find = choose(which)
                print(f"Đang dùng giải pháp {which}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            budget_text = input("Ngân sách: ")
            try:
                budget = check_budget(budget_text)
                show_pair(budget, find(outs, rets, budget))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            text = input("Các ngân sách (cách nhau bởi ;): ")
            try:
                for budget, pair in many_budgets(find, outs, rets, text):
                    show_pair(budget, pair)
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
