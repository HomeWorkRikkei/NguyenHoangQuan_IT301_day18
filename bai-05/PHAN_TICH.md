# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

Dữ liệu: mỗi sản phẩm là list `[mã, tên, giá (nghìn đồng)]`. Thứ tự xếp: giá tăng dần, cùng giá thì mã nhỏ hơn trước. Hàm so sánh duy nhất dùng cho cả ba thuật toán:

```
comes_before(a, b):
    nếu a.gia ≠ b.gia: trả a.gia < b.gia
    trả a.ma < b.ma
```

Mỗi lần gọi `comes_before` được đếm là **một phép so sánh**.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem theo giá | Lựa chọn thuật toán (str `1`/`2`/`3`) | Mỗi sản phẩm một dòng `<mã> \| <tên> \| <giá> nghìn`, cuối cùng `Số phép so sánh: <k>` | Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` · Bẫy 1: DMX101 và DMX102 cùng 690 → DMX101 trước ở cả ba thuật toán · Bẫy 2: 100 sp đã xếp → 4950 / 99 / 99; xếp ngược → 4950 / 4950 / 4950 · Bẫy 5: danh sách gốc giữ thứ tự nhập |
| 2. Thêm sản phẩm | Mã (str), tên (str), giá (str → int) | `Đã thêm <MÃ>` (viết hoa, bỏ khoảng trắng) | Bẫy 3: `Lỗi: Mã phải có dạng DMX và 3 chữ số` · `Lỗi: Mã đã có: <MÃ>` · `Lỗi: Tên sản phẩm không được để trống` · giá ngoài 10..100000, số thập phân, chữ: `Lỗi: Giá phải là số nguyên từ 10 đến 100000`. Lỗi thì danh sách không đổi |
| 3. Đo thời gian | — | Dòng tiêu đề `n \| selection (ms) \| bubble (ms) \| insertion (ms)` rồi 3 dòng cho n = 500, 1000, 2000 | Bẫy 4: dữ liệu dựng trước khi bấm giờ; mỗi thuật toán xếp bản chép của cùng một dữ liệu |
| 4. Thoát | — | `Tạm biệt!` | — |
| Menu chính sai | str khác 1–4 | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Thứ tự kiểm tra khi thêm: dạng mã → trùng mã → tên → giá. Chỉ khi mọi kiểm tra qua mới `append`.

## 2. Luồng chương trình (cả menu phụ)

```
products ← make_products()
LẶP:
    in menu chính; đọc chon
    nếu chon = "1":
        in menu phụ (1. Selection, 2. Bubble, 3. Insertion); đọc tt
        nếu tt ∉ {1,2,3}: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."; quay lại
        (rows, dem) ← sort_products(products, ALGORITHMS[tt-1])   # xếp trên bản chép
        in từng dòng rows; in "Số phép so sánh: dem"
    nếu chon = "2":
        đọc mã, tên, giá
        thử: in "Đã thêm " + add_product(...)
        lỗi ValueError e: in "Lỗi: e"
    nếu chon = "3":
        in tiêu đề bảng
        với mỗi (n, ms_sel, ms_bub, ms_ins) trong bench([500, 1000, 2000]): in một dòng (1 chữ số thập phân)
    nếu chon = "4": in "Tạm biệt!"; THOÁT
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

`bench(sizes)`: `rng ← random.Random(5)`; với mỗi n: dựng `data` gồm n sản phẩm ngẫu nhiên (**ngoài** phần tính giờ), rồi với từng thuật toán đo `timeit.timeit(lambda: sort_products(data, alg), number=1)`. Vì `sort_products` luôn xếp trên `products[:]`, `data` không bị đổi → ba thuật toán cùng đầu vào.

Cách đếm trong từng thuật toán:

- **Selection**: mỗi lần so `rows[j]` với phần tử nhỏ nhất hiện tại → luôn `n(n-1)/2`.
- **Bubble có cờ**: mỗi lần so cặp kề; lượt nào không đổi chỗ thì dừng → tốt nhất `n-1`, xấu nhất `n(n-1)/2`.
- **Insertion**: mỗi lần so phần tử đang chèn với `rows[j]`, **kể cả lần so cho kết quả "không nhỏ hơn" làm vòng dừng**; khi `j` về `-1` thì vòng dừng mà không so → tốt nhất `n-1`, xấu nhất `n(n-1)/2`.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Ban đầu: `[104(1290), 101(690), 107(890), 102(690), 110(2190)]` (viết tắt DMX104 → 104).

### Selection sort — 10 phép so sánh

| i | Các phép so (tìm nhỏ nhất trong đoạn i..4) | Số phép | Nhỏ nhất | List sau lượt |
|---|---|---|---|---|
| 0 | 101<104 ✓ (min=101); 107<101 ✗; 102<101 ✗ (cùng 690, mã 102 > 101); 110<101 ✗ | 4 | 101 | 101, 104, 107, 102, 110 |
| 1 | 107<104 ✓ (min=107); 102<107 ✓ (min=102); 110<102 ✗ | 3 | 102 | 101, 102, 107, 104, 110 |
| 2 | 104<107 ✗; 110<107 ✗ | 2 | 107 | không đổi |
| 3 | 110<104 ✗ | 1 | 104 | không đổi |

Tổng: 4 + 3 + 2 + 1 = **10**.

### Bubble sort có cờ — 9 phép so sánh

| Lượt | Các cặp so | Số phép | List sau lượt | Cờ |
|---|---|---|---|---|
| 1 | 104–101 đổi; 104–107 đổi (890<1290); 104–102 đổi; 104–110 giữ | 4 | 101, 107, 102, 104, 110 | True |
| 2 | 101–107 giữ; 107–102 đổi (690<890); 107–104 giữ | 3 | 101, 102, 107, 104, 110 | True |
| 3 | 101–102 giữ (cùng giá, 101<102); 102–107 giữ | 2 | không đổi | False → dừng |

Tổng: 4 + 3 + 2 = **9**.

### Insertion sort — 7 phép so sánh

| i | Chèn | Các phép so | Số phép | List sau bước |
|---|---|---|---|---|
| 1 | 101(690) | với 104: nhỏ hơn → dời; j = -1 dừng (không so) | 1 | 101, 104, 107, 102, 110 |
| 2 | 107(890) | với 104: nhỏ hơn → dời; với 101: không nhỏ hơn → dừng | 2 | 101, 107, 104, 102, 110 |
| 3 | 102(690) | với 104: dời; với 107: dời; với 101: cùng 690, mã 102 > 101 → dừng | 3 | 101, 102, 107, 104, 110 |
| 4 | 110(2190) | với 104: không nhỏ hơn → dừng | 1 | 101, 102, 107, 104, 110 |

Tổng: 1 + 2 + 3 + 1 = **7**.

Cả ba cho cùng kết quả `DMX101, DMX102, DMX107, DMX104, DMX110` và đếm **10 / 9 / 7**, khớp màn hình mẫu (Insertion: 7).

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 10.7 | 14.4 | 7.1 |
| 1000 | 43.7 | 60.0 | 29.8 |
| 2000 | 174.6 | 248.2 | 117.3 |

Phiên bản Python, máy đo: Python 3.12.10, Windows 11 Pro. Số liệu dao động vài phần trăm giữa các lần chạy (lần chạy lại: 2000 → 181.6 / 243.0 / 118.4 ms).

## 5. Nhận xét

**Khi n gấp đôi, thời gian tăng bao nhiêu lần?**

| Thuật toán | 500 → 1000 | 1000 → 2000 |
|---|---|---|
| Selection | 43.7 / 10.7 ≈ **4.1 lần** | 174.6 / 43.7 ≈ **4.0 lần** |
| Bubble | 60.0 / 14.4 ≈ **4.2 lần** | 248.2 / 60.0 ≈ **4.1 lần** |
| Insertion | 29.8 / 7.1 ≈ **4.2 lần** | 117.3 / 29.8 ≈ **3.9 lần** |

Cả ba đều tăng xấp xỉ **4 lần** khi n gấp đôi, đúng với độ phức tạp O(n²): (2n)² = 4n². Trên dữ liệu ngẫu nhiên, Insertion nhanh nhất (trung bình chỉ khoảng n²/4 phép so sánh và dời phần tử thay vì đổi chỗ), Bubble chậm nhất (khoảng n²/2 phép so sánh và rất nhiều lần đổi chỗ), Selection ở giữa (luôn n²/2 phép so sánh nhưng chỉ tối đa n-1 lần đổi chỗ).

**Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?**

- **Không phụ thuộc máy:** cùng dữ liệu thì số phép so sánh luôn như nhau trên mọi máy, mọi phiên bản Python; còn thời gian phụ thuộc CPU, phiên bản trình thông dịch (máy soạn đề Python 3.13 cho số khác máy này), tải hệ thống, bộ nhớ đệm.
- **Lặp lại được:** chạy lại thời gian dao động (174.6 rồi 181.6 ms), số phép so sánh thì không bao giờ đổi — kiểm tra tự động được (như `kiem_tra.py` kiểm tra 10 / 9 / 7, 4950 / 99 / 99).
- **Phản ánh bản chất giải thuật:** đếm ra đúng công thức `n(n-1)/2`, `n-1`... nên thấy ngay tốt nhất / xấu nhất (Bubble và Insertion chỉ n-1 khi dữ liệu đã xếp) mà không cần đo trên dữ liệu lớn.
- Hạn chế: số phép so sánh không tính chi phí đổi chỗ / dời phần tử (lý do Bubble chậm hơn Selection dù đếm có thể ít hơn), nên khi chọn thuật toán thực tế vẫn nên đo thời gian bổ sung — nhưng để **so sánh giải thuật** thì số phép so sánh là thước đo khách quan hơn.
