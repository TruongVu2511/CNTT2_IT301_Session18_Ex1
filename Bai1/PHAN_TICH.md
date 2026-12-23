# PHÂN TÍCH VÀ THIẾT KẾ: BẢNG GIÁ BÁCH HÓA XANH

## 1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không có | Danh sách mặt hàng tăng dần theo giá, cùng giá thì theo tên | Không có |
| 2. Thêm mặt hàng | Tên (str), giá (str) | `Đã thêm <tên>` | Tên rỗng: `Tên mặt hàng không được để trống`; trùng tên: `Mặt hàng đã có: <tên>`; giá sai: `Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | Tên (str), giá mới (str) | `Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | Tên rỗng; không có mặt hàng; giá sai |
| 4. Xem k món rẻ nhất | k (str) | In k mặt hàng rẻ nhất theo thứ tự tăng dần | `Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | Lựa chọn 5 | `Đang có <n> mặt hàng. Tạm biệt!` | Không có |

Các quy tắc kiểm tra:
- Tên được bỏ khoảng trắng ở hai đầu.
- Tên không phân biệt chữ hoa và chữ thường.
- Giá phải là số nguyên từ 1.000 đến 500.000.
- Khi dữ liệu không hợp lệ, chương trình báo lỗi và tiếp tục hiển thị menu.

## 2. Luồng chương trình
1. Gọi `make_items()` để tạo danh sách mặt hàng ban đầu.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1, gọi `sort_by_price()` rồi in bảng giá.
5. Nếu chọn 2, nhập tên và giá, gọi `add_item()`.
6. Nếu chọn 3, nhập tên và giá mới, gọi `update_price()`.
7. Nếu chọn 4, nhập k, gọi `cheapest()`.
8. Nếu có lỗi dữ liệu, bắt `ValueError` và in thông báo bắt đầu bằng `Lỗi:`.
9. Nếu chọn 5, in số mặt hàng và kết thúc chương trình.
10. Nếu lựa chọn không hợp lệ, thông báo và quay lại menu.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay
### 3.1. Giải thuật
Bước 1: Sao chép từng cặp `[tên, giá]` từ list gốc sang list mới.
Bước 2: Duyệt từng vị trí i từ 0 đến n - 2.
Bước 3: Giả sử phần tử tại i là nhỏ nhất, đặt `min_index = i`.
Bước 4: Duyệt các phần tử phía sau để tìm phần tử nhỏ nhất. So sánh giá trước; nếu giá bằng nhau thì so sánh tên.
Bước 5: Đổi chỗ phần tử nhỏ nhất tìm được với phần tử tại vị trí i.
Bước 6: Lặp lại đến khi list được sắp xếp tăng dần.
Bước 7: Trả về list mới, không làm thay đổi list gốc.

### 3.2. Lưu đồ
```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép từng cặp mặt hàng]
    B --> C[Đặt i = 0]
    C --> D{i < n - 1?}
    D -- Không --> K[Trả về list mới]
    D -- Có --> E[Đặt min_index = i]
    E --> F[Đặt j = i + 1]
    F --> G{j < n?}
    G -- Có --> H[So sánh giá và tên]
    H --> I{Phần tử j nhỏ hơn min_index?}
    I -- Có --> J[Cập nhật min_index = j]
    I -- Không --> L[Tăng j lên 1]
    J --> L
    L --> G
    G -- Không --> M[Đổi chỗ hai phần tử]
    M --> N[Tăng i lên 1]
    N --> D
    K --> O([Kết thúc])
```

### 3.3. Chạy tay trên 5 mặt hàng mẫu
List ban đầu:
```python
[
    ["Cải ngọt", 18000],
    ["Cà chua", 25000],
    ["Hành lá", 8000],
    ["Khoai tây", 32000],
    ["Cà rốt", 22000]
]
```

**Lượt 1:**
- i = 0, tìm giá nhỏ nhất trong cả 5 mặt hàng.
- Hành lá có giá 8000, nhỏ nhất.
- min_index = 2.
- Đổi Hành lá với Cải ngọt.
List sau lượt 1:
```python
[
    ["Hành lá", 8000],
    ["Cà chua", 25000],
    ["Cải ngọt", 18000],
    ["Khoai tây", 32000],
    ["Cà rốt", 22000]
]
```

**Lượt 2:**
- i = 1, tìm giá nhỏ nhất trong 4 mặt hàng còn lại.
- Cải ngọt có giá 18000, nhỏ nhất.
- min_index = 2.
- Đổi Cải ngọt với Cà chua.
List sau lượt 2:
```python
[
    ["Hành lá", 8000],
    ["Cải ngọt", 18000],
    ["Cà chua", 25000],
    ["Khoai tây", 32000],
    ["Cà rốt", 22000]
]
```

**Lượt 3:**
- i = 2, tìm giá nhỏ nhất trong 3 mặt hàng còn lại.
- Cà rốt có giá 22000, nhỏ nhất.
- min_index = 4.
- Đổi Cà rốt với Cà chua.
List sau lượt 3:
```python
[
    ["Hành lá", 8000],
    ["Cải ngọt", 18000],
    ["Cà rốt", 22000],
    ["Khoai tây", 32000],
    ["Cà chua", 25000]
]
```

**Lượt 4:**
- i = 3, so sánh Khoai tây giá 32000 với Cà chua giá 25000.
- Cà chua nhỏ hơn, min_index = 4.
- Đổi chỗ hai mặt hàng.
List sau lượt 4:
```python
[
    ["Hành lá", 8000],
    ["Cải ngọt", 18000],
    ["Cà rốt", 22000],
    ["Cà chua", 25000],
    ["Khoai tây", 32000]
]
```
Kết quả cuối cùng là danh sách tăng dần theo giá.

## 4. Số phép so sánh
Với n mặt hàng, Selection Sort thực hiện số phép so sánh:
`(n - 1) + (n - 2) + ... + 1`
Công thức:
`n * (n - 1) / 2`
Với 5 mặt hàng:
`5 * 4 / 2 = 10` phép so sánh.
Với 2.000 mặt hàng:
`2000 * 1999 / 2 = 1.999.000` phép so sánh.
Selection Sort vẫn phải tìm phần tử nhỏ nhất trong phần chưa sắp xếp ở mỗi lượt. Vì vậy, dù dữ liệu ban đầu đã gần được sắp xếp, số phép so sánh vẫn không giảm.
Độ phức tạp thời gian là O(n²).

## 5. Chép từng cặp
Nếu chỉ chép list bên ngoài bằng:
```python
result = items[:]
```
thì các cặp `[tên, giá]` bên trong vẫn được dùng chung với list gốc.
Nếu thay đổi giá của một mặt hàng trong list gốc, dữ liệu tương ứng trong list mới cũng bị thay đổi.
Vì vậy, cần chép cả từng cặp:
```python
result = [item[:] for item in items]
```
Cách này tạo list mới và tạo bản sao riêng cho từng cặp `[tên, giá]`.

Lợi ích:
- Sắp xếp list mới không làm thay đổi thứ tự nhập hàng của list gốc.
- Thay đổi giá trong list gốc không làm thay đổi bản sao đã tạo trước đó.
- Dữ liệu giữa hai list độc lập nhau.
Bộ nhớ phụ cần dùng là O(n), vì phải tạo thêm một list và sao chép n cặp mặt hàng.


















