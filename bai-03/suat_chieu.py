"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""

# Thông báo lỗi dùng chung (đúng từng chữ như đề)
TIME_ERROR = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
SEATS_ERROR = "Số ghế phải là số nguyên từ 0 đến 200"
QTY_ERROR = "Số vé phải từ 1 đến 10"


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def is_digits(text):
    """True nếu text khác rỗng và chỉ gồm các chữ số 0-9 (không nhận chữ số Unicode khác)."""
    return text != "" and all(ch in "0123456789" for ch in text)


def parse_int(text):
    """Đổi chuỗi sang số nguyên (cho phép dấu - ở đầu); không phải số nguyên thì trả None."""
    text = text.strip()
    digits = text[1:] if text.startswith("-") else text
    return int(text) if is_digits(digits) else None


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    # Đúng 5 ký tự: 2 chữ số, dấu ':', 2 chữ số (nên "9:15", "09-15" bị loại)
    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError(TIME_ERROR)
    hour_text, minute_text = time_text[:2], time_text[3:]
    if not is_digits(hour_text) or not is_digits(minute_text):
        raise ValueError(TIME_ERROR)
    hour, minute = int(hour_text), int(minute_text)
    # Giờ chiếu trong khoảng 08..23, phút 00..59
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError(TIME_ERROR)
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code_upper = code.strip().upper()
    for show in shows:
        if show[0].upper() == code_upper:
            return show
    raise ValueError("Không có suất " + code_upper)


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_upper = code.strip().upper()
    # Mã trống hoặc trùng (không phân biệt hoa thường)
    if code_upper == "" or any(show[0].upper() == code_upper for show in shows):
        raise ValueError("Mã suất trống hoặc đã có: " + code_upper)
    film_name = film.strip()
    if film_name == "":
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)
    seats = parse_int(seats_text)
    if seats is None or seats < 0 or seats > 200:
        raise ValueError(SEATS_ERROR)
    # Chỉ thêm khi mọi dữ liệu đều hợp lệ, nên lỗi không làm đổi lịch
    shows.append([code_upper, film_name, show_time, seats])
    return code_upper


def comes_before(show_a, show_b, mode):
    """True nếu suất a phải đứng trước suất b theo cách xếp mode; cùng khóa thì mã nhỏ hơn trước."""
    if mode == "gio":
        # Giờ dạng HH:MM cùng độ dài nên so chuỗi cũng là so thời gian
        if show_a[2] != show_b[2]:
            return show_a[2] < show_b[2]
    else:
        # Ghế trống giảm dần: nhiều ghế hơn đứng trước
        if show_a[3] != show_b[3]:
            return show_a[3] > show_b[3]
    return show_a[0].upper() < show_b[0].upper()


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = shows[:]  # bản chép nông: không đổi thứ tự lịch gốc
    size = len(rows)
    passes = 0
    for end in range(size - 1, 0, -1):
        passes += 1
        swapped = False  # cờ: lượt này có đổi chỗ không
        for k in range(end):
            # Cặp kề nhau sai thứ tự thì đổi chỗ
            if comes_before(rows[k + 1], rows[k], mode):
                rows[k], rows[k + 1] = rows[k + 1], rows[k]
                swapped = True
        if not swapped:
            break  # cả lượt không đổi chỗ: list đã xếp xong, dừng sớm
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty = parse_int(qty_text)
    if qty is None or qty < 1 or qty > 10:
        raise ValueError(QTY_ERROR)
    if qty > show[3]:
        raise ValueError("Suất " + show[0] + " chỉ còn " + str(show[3]) + " ghế")
    # Chỉ trừ ghế khi mọi kiểm tra đều qua
    show[3] -= qty
    return show[3]
