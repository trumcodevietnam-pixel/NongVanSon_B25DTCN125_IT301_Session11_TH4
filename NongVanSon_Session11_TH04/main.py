"""Chuong trinh menu dong lenh doc bao VnExpress. Chay: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Co san. In menu chinh."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history(reader):
    """Menu phu xem danh sach bai co the quay lai hoac tien toi."""
    print()
    print("----- XEM LỊCH SỬ -----")
    print("1. Danh sách quay lại được")
    print("2. Danh sách tiến tới được")
    choice = input("Chọn chức năng (1-2): ").strip()

    if choice == "1":
        items = history(reader, "back")
        print(", ".join(items) if items else "(trống)")
    elif choice == "2":
        items = history(reader, "forward")
        print(", ".join(items) if items else "(trống)")
    else:
        print("Lựa chọn không hợp lệ.")
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


def main():
    """Vong lap menu chinh; loi thao tac khong lam dung chuong trinh."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            code = input("Mã bài: ")
            try:
                print(f"Đang đọc: {visit(reader, code)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                print(f"Đang đọc: {go_back(reader)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                print(f"Đang đọc: {go_forward(reader)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            show_history(reader)
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        elif choice == "":
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
