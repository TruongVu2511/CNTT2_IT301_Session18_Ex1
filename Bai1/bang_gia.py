
"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    try:
        price = int(text)
    except (TypeError, ValueError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    clean_name = name.strip().lower()
    for i, item in enumerate(items):
        if item[0].strip().lower() == clean_name:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError("Mặt hàng đã có: " + clean_name)
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có mặt hàng " + clean_name)
    new_price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = new_price
    return items[index][0], old_price, new_price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    result = [item[:] for item in items]
    n = len(result)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if (result[j][1], result[j][0].lower()) < (
                result[min_index][1], result[min_index][0].lower()
            ):
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    try:
        k = int(k_text)
    except (TypeError, ValueError):
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(len(items)))
    if k < 1 or k > len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(len(items)))
    result = sort_by_price(items)
    return result[:k]
