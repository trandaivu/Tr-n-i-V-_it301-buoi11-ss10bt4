"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history(reader):
    """Menu phụ: chọn xem danh sách quay lại hoặc tiến tới."""
    print("1. Danh sách quay lại")
    print("2. Danh sách tiến tới")
    choice = input("Chọn danh sách (1-2): ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    codes = history(reader, "back" if choice == "1" else "forward")
    print(", ".join(codes) if codes else "(trống)")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:  # hết dữ liệu nhập: kết thúc êm
            choice = "6"
        try:
            if choice == "1":
                print(f"Đang đọc: {reader.current}")
            elif choice == "2":
                print(f"Đang đọc: {visit(reader, input('Mã bài: '))}")
            elif choice == "3":
                print(f"Đang đọc: {go_back(reader)}")
            elif choice == "4":
                print(f"Đang đọc: {go_forward(reader)}")
            elif choice == "5":
                show_history(reader)
            elif choice == "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except (ValueError, EOFError) as error:  # lỗi dữ liệu: báo rồi quay lại menu
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
