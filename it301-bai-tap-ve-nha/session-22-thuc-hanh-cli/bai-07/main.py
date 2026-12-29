"""Chương trình menu dòng lệnh đếm cách ghép sản phẩm theo mã giảm giá Sendo. Chạy: python main.py"""
from dem_cach_ghep import make_prices, check_voucher, choose, count_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====")
    print("1. Xem giá sản phẩm")
    print("2. Chọn giải pháp")
    print("3. Đếm cho một mã giảm giá")
    print("4. Đếm cho nhiều mã")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    count_fn = choose("2")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("Giá (nghìn đồng):", ", ".join(str(p) for p in prices))
            print(f"Có {len(prices)} sản phẩm")

        elif choice == "2":
            print("1. Thử mọi cặp")
            print("2. Bảng băm duyệt một lượt")
            w = input("Chọn giải pháp (1-2): ").strip()
            try:
                count_fn = choose(w)
                print(f"Đang dùng giải pháp {w}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            text = input("Mã giảm giá (nghìn đồng): ")
            try:
                voucher = check_voucher(text)
                ways = count_fn(prices, voucher)
                print(f"Mã {voucher}: {ways} cách ghép")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            text = input("Các mã giảm giá (cách nhau bởi ;): ")
            try:
                for voucher, ways in count_many(count_fn, prices, text):
                    print(f"Mã {voucher}: {ways} cách ghép")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in benchmark():
                print(f"n={n} | {ms_v1:.1f} | {ms_v2:.2f}")

        elif choice == "6":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
