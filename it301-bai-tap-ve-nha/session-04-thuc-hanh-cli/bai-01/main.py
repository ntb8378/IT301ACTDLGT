"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""


    
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, amount in enumerate(bills, 1):
        print(f"{index}. {money(amount)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    try:
        threshold = int(input("Ngưỡng (đồng): "))
        if threshold <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    print(f"Có {count_big(bills, threshold)} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_history(bills)
            elif choice == "2":
                amount = add_bill(bills, input("Số tiền hóa đơn (đồng): "))
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")
            elif choice == "3":
                count_menu(bills)
            elif choice == "4":
                amount = largest(bills)
                print("Chưa có hóa đơn nào." if amount is None else f"Hóa đơn lớn nhất: {money(amount)}")
            elif choice == "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
