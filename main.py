"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("\nChưa có đơn nào.")
        return

    for index, order in enumerate(orders):
        print(f"{index + 1}. {order[0]} | {order[1]} | {money(order[2])}")
        print("-----------------------------")


def add_order_main(orders):
    """Chức năng 2: Nhận đơn mã (`PC` + 4 chữ số, số tiền)"""
    code_order = input("Mã đơn: ")
    amount_order = input("Số tiền: ")
    try:
        order = add_order(orders, code_order, amount_order)
        print(f"Đã nhận đơn {order[0]} ({money(order[2])}).")
    except ValueError as error:
        print(f"Lỗi: {error}")


def cancel_order_main(orders):
    """Chức năng 3: Hủy đơn đang MOI theo mã."""
    code_order = input("Mã đơn: ")
    try:
        count = cancel_order(orders, code_order)
        print(f"Đã hủy {count} đơn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    pick = input("Chọn thao tác: ").strip()
    if pick == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif pick == "2":
        merged = merge_duplicates(orders)
        print(f"Đã gộp {merged} đơn trùng. Còn {len(orders)} đơn.")
    elif pick == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while (True):
        show_menu()
        choice = input("\nChọn chức năng (1-5): ").strip()
        print()
        match choice:
            case "1":
                show_orders(orders)
            case "2":
                add_order_main(orders)
            case "3":
                cancel_order_main(orders)
            case "4":
                clean_menu(orders)
            case "5":
                print("Đã chốt danh sách đơn. Tạm biệt!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
