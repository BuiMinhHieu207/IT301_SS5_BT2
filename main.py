"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank."""
from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc số nguyên trong khoảng cho phép; dữ liệu sai báo ValueError."""
    text = input(prompt).strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def main():
    """Vòng lặp menu; chức năng 2-4 yêu cầu nhập chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        if choice == "1":
            try:
                deposit_text = input("Tiền gửi (đồng): ")
                rate_text = input("Lãi suất (%/năm): ")
                new_principal = parse_money(deposit_text)
                new_rate = parse_rate(rate_text)
                principal = new_principal
                rate_bp = new_rate
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice in ("2", "3", "4"):
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue

            try:
                if choice == "2":
                    months = read_count(
                        "Số tháng: ", 1, 600,
                        "Số tháng phải là số nguyên từ 1 đến 600",
                    )
                    result = balance_after(principal, rate_bp, months)
                    print(f"Sau {months} tháng: {money(result)}")

                elif choice == "3":
                    target_text = input("Mục tiêu (đồng): ").strip()
                    target = parse_money(target_text)
                    months = months_to_reach(principal, rate_bp, target)
                    print(f"Cần {months} tháng để đạt {money(target)}.")

                else:
                    years = read_count(
                        "Số năm: ", 1, 50,
                        "Số năm phải là số nguyên từ 1 đến 50",
                    )
                    balances = yearly_table(principal, rate_bp, years)
                    for year, amount in enumerate(balances, start=1):
                        print(f"Năm {year}: {money(amount)}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
