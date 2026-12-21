"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")
            alg_choice = input("Chọn thuật toán (1-3): ").strip()
            if alg_choice in ("1", "2", "3"):
                algorithm = ALGORITHMS[int(alg_choice) - 1]
                sorted_rows, comparisons = sort_products(products, algorithm)
                for code, name, price in sorted_rows:
                    print(f"{code} | {name} | {price} nghìn")
                print(f"Số phép so sánh: {comparisons}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")

        elif choice == "2":
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            price_text = input("Giá (nghìn đồng): ")
            try:
                added_code = add_product(products, code, name, price_text)
                print(f"Đã thêm {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for n, ms_sel, ms_bub, ms_ins in bench((500, 1000, 2000)):
                print(f"{n} | {ms_sel:.1f} | {ms_bub:.1f} | {ms_ins:.1f}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
