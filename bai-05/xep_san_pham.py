"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]

# Thông báo lỗi (đúng từng chữ như đề)
CODE_ERROR = "Mã phải có dạng DMX và 3 chữ số"
PRICE_ERROR = "Giá phải là số nguyên từ 10 đến 100000"


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def is_digits(text):
    """True nếu text khác rỗng và chỉ gồm các chữ số 0-9."""
    return text != "" and all(ch in "0123456789" for ch in text)


def parse_int(text):
    """Đổi chuỗi sang số nguyên (cho phép dấu - ở đầu); "1.5", chữ, rỗng thì trả None."""
    text = text.strip()
    digits = text[1:] if text.startswith("-") else text
    return int(text) if is_digits(digits) else None


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code_upper = code.strip().upper()
    # Mã đúng 6 ký tự: "DMX" và 3 chữ số
    if len(code_upper) != 6 or not code_upper.startswith("DMX") or not is_digits(code_upper[3:]):
        raise ValueError(CODE_ERROR)
    if any(product[0] == code_upper for product in products):
        raise ValueError("Mã đã có: " + code_upper)
    product_name = name.strip()
    if product_name == "":
        raise ValueError("Tên sản phẩm không được để trống")
    price = parse_int(price_text)
    if price is None or price < 10 or price > 100000:
        raise ValueError(PRICE_ERROR)
    # Chỉ thêm khi mọi dữ liệu hợp lệ: lỗi không làm đổi danh sách
    products.append([code_upper, product_name, price])
    return code_upper


def comes_before(product_a, product_b):
    """True nếu sản phẩm a đứng trước b: giá nhỏ hơn, cùng giá thì mã nhỏ hơn."""
    if product_a[2] != product_b[2]:
        return product_a[2] < product_b[2]
    return product_a[0] < product_b[0]


def selection_sort(rows):
    """Selection sort tại chỗ trên rows; trả số phép so sánh (luôn n(n-1)/2)."""
    count = 0
    size = len(rows)
    for i in range(size - 1):
        min_index = i  # vị trí nhỏ nhất trong phần chưa xếp
        for j in range(i + 1, size):
            count += 1
            if comes_before(rows[j], rows[min_index]):
                min_index = j
        if min_index != i:
            rows[i], rows[min_index] = rows[min_index], rows[i]
    return count


def bubble_sort(rows):
    """Bubble sort có cờ dừng sớm tại chỗ trên rows; trả số phép so sánh."""
    count = 0
    for end in range(len(rows) - 1, 0, -1):
        swapped = False  # cờ: lượt này có đổi chỗ không
        for k in range(end):
            count += 1
            if comes_before(rows[k + 1], rows[k]):
                rows[k], rows[k + 1] = rows[k + 1], rows[k]
                swapped = True
        if not swapped:
            break  # cả lượt không đổi chỗ: đã xếp xong
    return count


def insertion_sort(rows):
    """Insertion sort tại chỗ trên rows; trả số phép so sánh (kể cả lần so làm vòng dừng)."""
    count = 0
    for i in range(1, len(rows)):
        current = rows[i]  # phần tử cần chèn vào phần đã xếp bên trái
        j = i - 1
        while j >= 0:
            count += 1
            if comes_before(current, rows[j]):
                rows[j + 1] = rows[j]  # dời phần tử lớn hơn sang phải
                j -= 1
            else:
                break  # lần so này làm vòng dừng, vẫn được đếm
        rows[j + 1] = current
    return count


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    sorters = {"selection": selection_sort, "bubble": bubble_sort, "insertion": insertion_sort}
    if algorithm not in sorters:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    rows = products[:]  # bản chép: danh sách gốc giữ nguyên thứ tự
    count = sorters[algorithm](rows)
    return rows, count


def make_random_products(size, rng):
    """Dựng size sản phẩm ngẫu nhiên (mã, tên, giá 10..100000) bằng bộ sinh rng."""
    return [["DMX%03d" % rng.randint(0, 999), "SP", rng.randint(10, 100000)] for _ in range(size)]


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    results = []
    for size in sizes:
        data = make_random_products(size, rng)  # dựng dữ liệu NGOÀI phần tính giờ
        row = [size]
        for algorithm in ALGORITHMS:
            # sort_products tự xếp trên bản chép nên ba thuật toán cùng một đầu vào
            seconds = timeit.timeit(lambda: sort_products(data, algorithm), number=1)
            row.append(seconds * 1000)
        results.append(tuple(row))
    return results
