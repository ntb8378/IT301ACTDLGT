"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ. Chạy: python main.py"""
from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_stock()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            for idx, (code, name) in enumerate(items):
                print(f"{idx}. {code} | {name}")

        elif choice == "2":
            raw_code = input("Mã sản phẩm: ")
            try:
                code = check_code(raw_code)
                pos, steps = find_item(items, code)
                if pos is not None:
                    print(f"Tìm thấy {code} | {items[pos][1]} ở vị trí {pos} ({steps} lần xét)")
                else:
                    print(f"Không có {code} ({steps} lần xét)")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            raw_code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            try:
                code, pos = add_item(items, raw_code, name)
                print(f"Đã thêm {code} ở vị trí {pos}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
