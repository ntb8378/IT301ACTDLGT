"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    try:
        k = int(input("Số lượt cần xem: "))
        rows = latest(logs, k)
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    for index, (card, minute) in enumerate(rows, 1):
        print(f"{index}. {to_text(minute)} | {card}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        card, minute = add_swipe(logs, card, time_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi lượt {card} lúc {to_text(minute)}. Tổng {len(logs)} lượt.")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ")
    print("2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()
    if choice == "1":
        card = input("Mã thẻ: ").strip().upper()
        print(f"Thẻ {card} quẹt {count_card(logs, card)} lượt.")
    elif choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Nhật ký đang trống.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    previous = None
    for size, first, second in benchmark(SIZES):
        if previous is None:
            print(f"{size} | {first:.2f} | {second:.2f}")
        else:
            print(f"{size} | {first:.2f} (x{first / previous[0]:.1f}) | {second:.2f} (x{second / previous[1]:.1f})")
        previous = first, second


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                latest_menu(logs)
            elif choice == "2":
                add_menu(logs)
            elif choice == "3":
                search_menu(logs)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Đã lưu nhật ký. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            return


if __name__ == "__main__":
    main()
