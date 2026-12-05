# Bản tham khảo có hỗ trợ AI.
"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                k = read_number("Số giao dịch: ", "Số giao dịch phải là số nguyên dương")
                if k < 1:
                    raise ValueError("Số giao dịch phải là số nguyên dương")
                for code, content, amount in latest_first(txs, k):
                    print(f"{code} | {content} | {money(amount)}")
            elif choice == "2":
                content = input("Nội dung: ")
                amount = input("Số tiền (âm là tiền ra): ")
                code, _, value = add_tx(txs, content, amount)
                print(f"Đã ghi {code}: {money(value)}.")
            elif choice == "3":
                error = "Số phần tử phải là số nguyên từ 1 đến 100"
                n = read_number("Số phần tử: ", error)
                if not 1 <= n <= 100:
                    raise ValueError(error)
                print("số phần tử | getsizeof (byte)")
                for count, size in capacity_steps(n):
                    print(f"{count} | {size}")
            elif choice == "4":
                print("n | insert(0) (ms) | đọc từ cuối (ms)")
                for n, slow, fast in benchmark(SIZES):
                    print(f"{n} | {slow:.3f} | {fast:.3f}")
            elif choice == "5":
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


def read_number(prompt, error):
    text = input(prompt).strip()
    if not text.isdecimal():
        raise ValueError(error)
    try:
        return int(text)
    except ValueError:
        raise ValueError(error) from None


if __name__ == "__main__":
    main()
