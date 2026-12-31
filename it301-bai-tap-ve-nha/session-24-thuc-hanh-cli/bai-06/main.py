"""Chương trình menu dòng lệnh đếm bước tìm giá vé Traveloka. Chạy: python main.py"""
from dem_buoc import make_prices, parse_price, linear_steps, binary_steps, parse_sizes, step_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TRAVELOKA - ĐẾM BƯỚC TÌM GIÁ VÉ =====")
    print("1. Xem danh sách giá")
    print("2. Tìm một giá vé")
    print("3. Bảng số bước ở trường hợp xấu nhất")
    print("4. Thoát")


def place(index):
    """Có sẵn. Vị trí in ra cho người dùng: đếm từ 1; -1 thành "không có"."""
    return "không có" if index == -1 else "vị trí %d" % (index + 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("Giá vé (nghìn đồng): " + " ".join(str(price) for price in prices))
            print("Có %d chuyến" % len(prices))
        elif choice == "2":
            try:
                target = parse_price(input("Giá vé cần tìm: "))
                linear_index, linear_count = linear_steps(prices, target)
                binary_index, binary_count = binary_steps(prices, target)
                print("Giá %d: tuần tự %s sau %d bước | nhị phân %s sau %d bước" %
                      (target, place(linear_index), linear_count, place(binary_index), binary_count))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            try:
                sizes = parse_sizes(input("Nhập các kích thước: "))
                rows = step_table(sizes)
                for size, linear_count, binary_count in rows:
                    print("n = %d | tuần tự %d bước | nhị phân %d bước" %
                          (size, linear_count, binary_count))
                if len(rows) >= 2:
                    _, previous_linear, previous_binary = rows[-2]
                    _, last_linear, last_binary = rows[-1]
                    linear_ratio = last_linear / previous_linear if previous_linear else 0
                    binary_difference = last_binary - previous_binary
                    print("Gấp đôi n: tuần tự tăng %.2f lần, nhị phân thêm %d bước" %
                          (linear_ratio, binary_difference))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            print("Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
