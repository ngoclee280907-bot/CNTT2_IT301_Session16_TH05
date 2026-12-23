# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Input | Output / Lỗi |
|---|---|---|
| `make_products()` | Không có | Tạo danh sách sản phẩm mẫu |
| `add_product()` | Mã, tên, giá | Thêm sản phẩm hoặc báo lỗi dữ liệu |
| `sort_products()` | Danh sách, thuật toán | Danh sách đã xếp và số phép so sánh |
| `bench()` | Số lượng sản phẩm | Thời gian chạy 3 thuật toán |
| `main()` | Lựa chọn menu | Thực hiện chức năng tương ứng |

Các lỗi khi thêm sản phẩm:
- Mã sai: `Mã phải có dạng DMX và 3 chữ số`
- Mã trùng: `Mã đã có: <mã>`
- Tên rỗng: `Tên sản phẩm không được để trống`
- Giá sai: `Giá phải là số nguyên từ 10 đến 100000`

## 2. Luồng chương trình (cả menu phụ)

Chương trình tạo danh sách sản phẩm mẫu rồi hiển thị menu chính:

- **1:** Xem sản phẩm, chọn tiếp một trong ba thuật toán ở menu phụ.
- **2:** Nhập mã, tên, giá để thêm sản phẩm.
- **3:** Đo thời gian chạy của ba thuật toán.
- **4:** Thoát chương trình.

Nếu nhập sai lựa chọn hoặc dữ liệu thì chương trình hiển thị thông báo lỗi.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Danh sách ban đầu: `104, 101, 107, 102, 110`

### Selection sort

| Lượt | Danh sách |
|---|---|
| Ban đầu | 104, 101, 107, 102, 110 |
| 1 | 102, 101, 107, 104, 110 |
| 2 | 102, 101, 107, 104, 110 |
| 3 | 102, 101, 104, 107, 110 |
| 4 | 102, 101, 104, 107, 110 |

Số phép so sánh: **10**.

### Bubble sort

| Lượt | Danh sách |
|---|---|
| Ban đầu | 104, 101, 107, 102, 110 |
| 1 | 101, 104, 102, 107, 110 |
| 2 | 101, 102, 104, 107, 110 |
| 3 | 101, 102, 104, 107, 110 |

Số phép so sánh: **9**.

### Insertion sort

| Lượt | Danh sách |
|---|---|
| Ban đầu | 104, 101, 107, 102, 110 |
| 1 | 101, 104, 107, 102, 110 |
| 2 | 101, 107, 104, 102, 110 |
| 3 | 101, 102, 107, 104, 110 |
| 4 | 101, 102, 104, 107, 110 |

Số phép so sánh: **7**.

Kết quả cuối cùng của cả ba thuật toán: `101, 102, 104, 107, 110`.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---:|---:|---:|---:|
| 500 | 10.17 | 11.01 | 4.52 |
| 1000 | 34.56 | 38.97 | 18.30 |
| 2000 | 178.56 | 171.18 | 76.79 |

**Phiên bản Python, máy đo:** Python 3.13.13, MacBook Air M5

## 5. Nhận xét

Cả ba thuật toán đều xếp đúng sản phẩm. Với dữ liệu thử nghiệm, Insertion sort có số phép so sánh và thời gian chạy thấp nhất. Cả ba thuật toán đều có độ phức tạp O(n²) trong trường hợp xấu.