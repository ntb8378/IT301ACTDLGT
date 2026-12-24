"""Chương trình menu dòng lệnh lịch giao đơn Long Châu. Chạy: python main.py"""
from don_giao import make_sources, add_order, merge_orders, earliest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====")
    print("1. Xem đơn của hai kho")
    print("2. Thêm đơn vào một kho")
    print("3. Xem lịch giao chung")
    print("4. Xem k đơn sớm nhất")
    print("5. Thoát")



def show_rows(rows):
    """Có sẵn. In từng dòng "1. 07:45 | LC1002"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store_a, store_b = make_sources()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn (1-5): ")
        match choice:
            case "1":
                print("Kho A (Quận 1):")
                show_rows(store_a)
                print("Kho B (Thủ Đức):")
                show_rows(store_b)
            case "2":
                store_choice = input("Nhập kho (A/B): ").strip().upper()
                code = input("Nhập mã đơn (LCxxxx): ").strip()
                time_text = input("Nhập giờ giao (HH:MM): ").strip()
                try:
                    add_order(store_a if store_choice == "A" else store_b, store_b if store_choice == "A" else store_a, code, time_text)
                    print(f"Đã thêm {code.upper()} vào kho {store_choice}")
                except ValueError as e:
                    print("Lỗi:", e)
            case "3":
                merged, comparisons = merge_orders(store_a, store_b)
                show_rows(merged)
                print(f"Tổng {len(merged)} đơn, {comparisons} phép so sánh")
            case "4":
                k_text = input("Nhập số đơn k (1-8): ").strip()
                try:
                    earliest_orders = earliest(store_a, store_b, k_text)
                    show_rows(earliest_orders)
                except ValueError as e:
                    print("Lỗi:", e)
            case "5":
                print(f"Đang có {len(store_a) + len(store_b)} đơn. Tạm biệt!")
                break
    raise NotImplementedError


if __name__ == "__main__":
    main()
