# Phân tích và thiết kế: lịch suất chiếu Galaxy

Dữ liệu: mỗi suất là list `[mã, tên phim, giờ "HH:MM", số ghế trống]`. Lịch gốc `shows` giữ thứ tự nhập; mọi lần xem đều xếp trên **bản chép** `shows[:]`.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Lựa chọn menu phụ (str: `1` hoặc `2`) | Mỗi suất một dòng `<mã> \| <giờ> \| <phim> \| <k> ghế trống` (0 ghế: `Hết vé`), cuối cùng `(xếp xong sau <k> lượt)` | Menu phụ khác 1/2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` · Bẫy 1: S1 và S5 cùng 42 ghế → S1 in trước (so mã) · Bẫy 2: lịch đã xếp → `(xếp xong sau 1 lượt)`; lệch một cặp kề → 2 lượt · Bẫy 5: xem theo giờ rồi theo ghế, lịch gốc vẫn S1..S5 |
| 2. Thêm suất | Mã (str), tên phim (str), giờ (str `HH:MM`), số ghế (str → int) | `Đã thêm suất <MÃ>` (mã viết hoa, đã bỏ khoảng trắng) | `Lỗi: Mã suất trống hoặc đã có: <MÃ>` · `Lỗi: Tên phim không được để trống` · Bẫy 3 (`07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ): `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` · ghế ngoài 0..200 / không phải số nguyên: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200`. Lỗi thì lịch không đổi |
| 3. Đặt vé | Mã suất (str), số vé (str → int) | `Đặt vé thành công. Còn <k> ghế` | Bẫy 4: mã không có → `Lỗi: Không có suất <MÃ>` · 0, 11, chữ → `Lỗi: Số vé phải từ 1 đến 10` · đặt quá / suất hết vé → `Lỗi: Suất <MÃ> chỉ còn <k> ghế`. Lỗi thì số ghế không đổi |
| 4. Thoát | — | `Tạm biệt!` | — |
| Menu chính sai | str bất kỳ khác 1–4 | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Thứ tự kiểm tra khi thêm suất: mã → tên → giờ → ghế (đúng thứ tự nhập). Khi đặt vé: tìm suất → số vé → đủ ghế. Chỉ khi mọi kiểm tra qua mới `append` / trừ ghế, nên lỗi không làm thay đổi dữ liệu.

## 2. Luồng chương trình (cả menu phụ)

```
shows ← make_shows()
LẶP:
    in menu chính; đọc chon
    nếu chon = "1":
        in menu phụ; đọc cach
        nếu cach = "1": mode ← "gio"; nếu cach = "2": mode ← "ghe"
        ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."; quay lại menu chính
        (rows, so_luot) ← sort_shows(shows, mode)      # bản chép, lịch gốc không đổi
        in từng suất của rows; in "(xếp xong sau so_luot lượt)"
    nếu chon = "2":
        đọc mã, tên, giờ, ghế
        thử: ma ← add_show(...); in "Đã thêm suất ma"
        lỗi ValueError e: in "Lỗi: e"
    nếu chon = "3":
        đọc mã, số vé
        thử: con ← book(...); in "Đặt vé thành công. Còn con ghế"
        lỗi ValueError e: in "Lỗi: e"
    nếu chon = "4": in "Tạm biệt!"; THOÁT
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Hàm nghiệp vụ (`check_time`, `find_show`, `add_show`, `sort_shows`, `book`) chỉ trả giá trị hoặc báo `ValueError`; `main.py` lo việc `input()` / `print()` và bắt lỗi nên chương trình không dừng giữa chừng (hết dữ liệu vào – EOF – cũng thoát êm).

## 3. Hàm so sánh cho hai cách xếp

`comes_before(a, b, mode)` trả `True` khi suất `a` phải đứng **trước** suất `b`:

```
comes_before(a, b, mode):
    nếu mode = "gio":
        nếu a.gio ≠ b.gio: trả a.gio < b.gio      # giờ tăng dần ("HH:MM" cùng độ dài nên so chuỗi = so thời gian)
    ngược lại (mode = "ghe"):
        nếu a.ghe ≠ b.ghe: trả a.ghe > b.ghe      # ghế trống giảm dần
    trả a.ma < b.ma                                # cùng khóa: mã nhỏ hơn trước (Bẫy 1)
```

Vì `comes_before` là so sánh **nghiêm ngặt** (hai suất bằng nhau hoàn toàn thì trả `False`), Bubble sort chỉ đổi chỗ khi cặp kề thực sự sai thứ tự → thuật toán ổn định và dừng được.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

1. `rows ← bản chép của shows`; `n ← len(rows)`; `so_luot ← 0`.
2. Cho `end` chạy từ `n-1` xuống `1` (phần cuối từ `end+1` trở đi đã đúng chỗ):
   1. `so_luot ← so_luot + 1`; `doi_cho ← False`.
   2. Với `k` từ `0` đến `end-1`: nếu `comes_before(rows[k+1], rows[k], mode)` thì đổi chỗ `rows[k]`, `rows[k+1]` và đặt `doi_cho ← True`.
   3. Nếu `doi_cho = False` → list đã xếp xong, **dừng sớm**.
3. Trả `(rows, so_luot)`. List rỗng hoặc 1 phần tử: không vào vòng lặp → 0 lượt.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["rows ← shows[:]<br/>n ← len(rows), so_luot ← 0, end ← n-1"]
    B --> C{end ≥ 1?}
    C -- Không --> Z(["Trả (rows, so_luot)"])
    C -- Có --> D["so_luot += 1<br/>doi_cho ← False, k ← 0"]
    D --> E{k < end?}
    E -- Có --> F{"comes_before(rows[k+1], rows[k])?"}
    F -- Có --> G["Đổi chỗ rows[k], rows[k+1]<br/>doi_cho ← True"]
    F -- Không --> H[k += 1]
    G --> H
    H --> E
    E -- Không --> I{doi_cho?}
    I -- Không --> Z
    I -- Có --> J[end -= 1]
    J --> C
```

### Chạy tay: xếp theo giờ trên 5 suất mẫu

Ban đầu: `[S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50]`

**Lượt 1** (`end = 4`, so 4 cặp):

| Cặp so | Sai thứ tự? | List sau bước |
|---|---|---|
| S1 19:30 – S2 09:15 | Có → đổi | S2, S1, S3, S4, S5 |
| S1 19:30 – S3 14:00 | Có → đổi | S2, S3, S1, S4, S5 |
| S1 19:30 – S4 10:45 | Có → đổi | S2, S3, S4, S1, S5 |
| S1 19:30 – S5 21:50 | Không | S2, S3, S4, S1, S5 |

Sau lượt 1: `[S2 09:15, S3 14:00, S4 10:45, S1 19:30, S5 21:50]`, cờ `doi_cho = True` → chạy tiếp. (S5 – giờ muộn nhất – đã đúng chỗ cuối.)

**Lượt 2** (`end = 3`, so 3 cặp):

| Cặp so | Sai thứ tự? | List sau bước |
|---|---|---|
| S2 09:15 – S3 14:00 | Không | S2, S3, S4, S1, S5 |
| S3 14:00 – S4 10:45 | Có → đổi | S2, S4, S3, S1, S5 |
| S3 14:00 – S1 19:30 | Không | S2, S4, S3, S1, S5 |

Sau lượt 2: `[S2 09:15, S4 10:45, S3 14:00, S1 19:30, S5 21:50]`, cờ `doi_cho = True` → chạy tiếp.

**Lượt 3** (`end = 2`, so 2 cặp): S2–S4 không đổi, S4–S3 không đổi.

Sau lượt 3: list không đổi, cờ `doi_cho = False` → **dừng**. Kết quả `(xếp xong sau 3 lượt)`, đúng màn hình mẫu.

**Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy?** Sau lượt 2 list *thực ra* đã đúng thứ tự, nhưng thuật toán không biết điều đó: lượt 2 vẫn có đổi chỗ (`doi_cho = True`), và một lần đổi chỗ có thể làm một cặp phía trước trở nên sai. Cách duy nhất để *chứng minh* list đã xếp là đi hết một lượt mà không gặp cặp kề nào sai thứ tự — đó chính là lượt 3. Cũng vì vậy mà một lịch đã xếp sẵn tốn đúng 1 lượt (lượt kiểm tra), còn lịch lệch một cặp kề tốn 2 lượt (1 lượt sửa + 1 lượt kiểm tra) — Bẫy 2.
