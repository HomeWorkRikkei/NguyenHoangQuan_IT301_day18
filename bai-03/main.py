"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu vào (EOF) thì trả None để chương trình thoát êm."""
    try:
        return input(prompt)
    except EOFError:
        return None


def format_show(show):
    """Một dòng hiển thị suất chiếu; 0 ghế thì in "Hết vé"."""
    seats_text = "Hết vé" if show[3] == 0 else str(show[3]) + " ghế trống"
    return show[0] + " | " + show[2] + " | " + show[1] + " | " + seats_text


def view_shows(shows):
    """Chức năng 1: menu phụ chọn cách xếp rồi in danh sách và số lượt."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    choice = read_line("Xếp theo (1-2): ")
    if choice is None:
        return
    modes = {"1": "gio", "2": "ghe"}
    mode = modes.get(choice.strip())
    if mode is None:
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return
    rows, passes = sort_shows(shows, mode)
    for show in rows:
        print(format_show(show))
    print("(xếp xong sau " + str(passes) + " lượt)")


def add_show_screen(shows):
    """Chức năng 2: nhập thông tin suất mới và thêm vào lịch."""
    code = read_line("Mã suất: ")
    film = read_line("Tên phim: ")
    time_text = read_line("Giờ chiếu (HH:MM): ")
    seats_text = read_line("Số ghế trống: ")
    if None in (code, film, time_text, seats_text):
        return
    try:
        new_code = add_show(shows, code, film, time_text, seats_text)
        print("Đã thêm suất " + new_code)
    except ValueError as error:
        print("Lỗi:", error)


def book_screen(shows):
    """Chức năng 3: nhập mã suất, số vé và đặt vé."""
    code = read_line("Mã suất: ")
    qty_text = read_line("Số vé: ")
    if code is None or qty_text is None:
        return
    try:
        remaining = book(shows, code, qty_text)
        print("Đặt vé thành công. Còn " + str(remaining) + " ghế")
    except ValueError as error:
        print("Lỗi:", error)


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()  # lịch gốc theo thứ tự nhập
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-4): ")
        if choice is None:
            break  # hết dữ liệu vào thì thoát
        choice = choice.strip()
        if choice == "1":
            view_shows(shows)
        elif choice == "2":
            add_show_screen(shows)
        elif choice == "3":
            book_screen(shows)
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
