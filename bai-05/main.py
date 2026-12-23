"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu vào (EOF) thì trả None để chương trình thoát êm."""
    try:
        return input(prompt)
    except EOFError:
        return None


def view_products(products):
    """Chức năng 1: menu phụ chọn thuật toán, in danh sách đã xếp và số phép so sánh."""
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")
    choice = read_line("Chọn thuật toán (1-3): ")
    if choice is None:
        return
    choice = choice.strip()
    if choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        return
    rows, count = sort_products(products, ALGORITHMS[int(choice) - 1])
    for product in rows:
        print(product[0] + " | " + product[1] + " | " + str(product[2]) + " nghìn")
    print("Số phép so sánh: " + str(count))


def add_product_screen(products):
    """Chức năng 2: nhập và thêm sản phẩm mới."""
    code = read_line("Mã sản phẩm: ")
    name = read_line("Tên sản phẩm: ")
    price_text = read_line("Giá (nghìn đồng): ")
    if None in (code, name, price_text):
        return
    try:
        print("Đã thêm " + add_product(products, code, name, price_text))
    except ValueError as error:
        print("Lỗi:", error)


def bench_screen():
    """Chức năng 3: đo thời gian ba thuật toán với n = 500, 1000, 2000."""
    print("n | selection (ms) | bubble (ms) | insertion (ms)")
    for size, selection_ms, bubble_ms, insertion_ms in bench([500, 1000, 2000]):
        print(f"{size} | {selection_ms:.1f} | {bubble_ms:.1f} | {insertion_ms:.1f}")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()  # danh sách gốc theo thứ tự nhập
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-4): ")
        if choice is None:
            break  # hết dữ liệu vào thì thoát
        choice = choice.strip()
        if choice == "1":
            view_products(products)
        elif choice == "2":
            add_product_screen(products)
        elif choice == "3":
            bench_screen()
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
