"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def _parse_int(text, error_message):
    """Chuyển chuỗi sang số nguyên (bỏ khoảng trắng hai đầu); sai định dạng thì báo ValueError."""
    if not isinstance(text, str):
        raise ValueError(error_message)
    cleaned = text.strip()
    if not cleaned:
        raise ValueError(error_message)
    sign = 1
    digits = cleaned
    if cleaned[0] in ("+", "-"):
        if cleaned[0] == "-":
            sign = -1
        digits = cleaned[1:]
    if not digits.isdigit():
        raise ValueError(error_message)
    return sign * int(digits)


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    error_message = "Giá phải là số nguyên từ 1000 đến 500000"
    value = _parse_int(text, error_message)
    if value < 1000 or value > 500000:
        raise ValueError(error_message)
    return value


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().casefold()
    for idx, row in enumerate(items):
        if row[0].strip().casefold() == target:
            return idx
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Mặt hàng đã có: {clean_name}")
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có mặt hàng {clean_name}")
    new_price = check_price(price_text)
    old_name = items[idx][0]
    old_price = items[idx][1]
    items[idx][1] = new_price
    return (old_name, old_price, new_price)


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    copied = [row[:] for row in items]
    n = len(copied)

    for i in range(n - 1):
        min_idx = i
        min_key = (copied[min_idx][1], copied[min_idx][0])
        for j in range(i + 1, n):
            cand_key = (copied[j][1], copied[j][0])
            if cand_key < min_key:
                min_idx = j
                min_key = cand_key
        if min_idx != i:
            copied[i], copied[min_idx] = copied[min_idx], copied[i]

    return copied


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    n = len(items)
    error_message = f"Số mặt hàng phải từ 1 đến {n}"
    k = _parse_int(k_text, error_message)
    if k < 1 or k > n:
        raise ValueError(error_message)
    sorted_items = sort_by_price(items)
    return sorted_items[:k]
