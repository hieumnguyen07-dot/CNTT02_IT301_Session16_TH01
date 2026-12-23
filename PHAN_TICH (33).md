# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem bảng giá tăng dần | Không có (chọn 1) | Danh sách 1. <tên> - <giá> đ/kg xếp giá tăng dần, cùng giá theo tên | Không làm đổi thứ tự items gốc (Bẫy 4); cùng giá ổn định theo tên (Bẫy 3) |
| 2\. Thêm mặt hàng | name (str), price_text (str) | Đã thêm <tên\_đã\_strip> | Lỗi: Tên mặt hàng không được để trống; Lỗi: Mặt hàng đã có: <tên> (Bẫy 1); Lỗi: Giá phải là số nguyên từ 1000 đến 500000 (Bẫy 2) |
| 3\. Đổi giá | name (str), price_text (str) | Đã đổi giá <tên_gốc>: <giá\_cũ> -> <giá\_mới> | Lỗi: Không có mặt hàng <tên> (Bẫy 1); Lỗi: Giá phải là số nguyên từ 1000 đến 500000 (Bẫy 2) |
| 4\. Xem k món rẻ nhất | k_text (str) | k dòng đầu của bảng xếp tăng dần | Lỗi: Số mặt hàng phải từ 1 đến <n> (Bẫy 2/ngoài biên) |
| 5\. Thoát | Chọn 5 | Đang có <n> mặt hàng. Tạm biệt! | Dừng vòng lặp sạch sẽ |
| Menu sai | choice (str) | — | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo items = make_items().
2. Vào vòng lặp vô hạn:
   * Gọi show_menu(), đọc choice = input("Chọn chức năng (1-5): ").strip().
   * Nếu choice == "1": gọi show_rows(sort_by_price(items)).
   * Nếu choice == "2": đọc name, price_text; gọi add_item(items, name, price_text); bắt ValueError in Lỗi: <msg>, thành công in Đã thêm <name>.
   * Nếu choice == "3": đọc name, price_text; gọi update_price(items, name, price_text); bắt ValueError in Lỗi: <msg>, thành công in Đã đổi giá <old_name>: <old_price> -> <new_price>.
   * Nếu choice == "4": đọc k_text; gọi cheapest(items, k_text); bắt ValueError in Lỗi: <msg>, thành công gọi show_rows(...).
   * Nếu choice == "5": in Đang có <len(items)> mặt hàng. Tạm biệt! và break.
   * Ngược lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật (B1, B2, ...)

* **B1 (Sao chép sâu):** Tạo copied = \[row\[:\] for row in items\], đặt n = len(copied).
* **B2 (Lặp vị trí đích):** Với i từ 0 đến n - 2:
  * Đặt min_idx = i, min_key = (copied\[i\]\[1\], copied\[i\]\[0\]).
* **B3 (Tìm phần tử nhỏ nhất phần còn lại):** Với j từ i + 1 đến n - 1:
  * Tính cand_key = (copied\[j\]\[1\], copied\[j\]\[0\]).
  * Nếu cand_key < min_key, cập nhật min_idx = j, min_key = cand_key.
* **B4 (Đổi chỗ nếu cần):** Nếu min_idx != i, hoán đổi copied\[i\] và copied\[min_idx\].
* **B5 (Trả kết quả):** Sau vòng lặp trả về copied.

### Lưu đồ

\[Bắt đầu\] -> \[B1: copied = \[r\[:\] for r in items\]; i = 0\] -> (i < n - 1?) --Sai--> \[Trả về copied\] -> \[Kết thúc\] | Đúng \[B2: min_idx = i; j = i + 1\] -> (j < n?) --Sai--> \[B4: nếu min_idx != i đổi chỗ\] -> \[i += 1\] -> (i < n - 1?) | Đúng \[B3: nếu (copied\[j\]\[1\], copied\[j\]\[0\]) < (copied\[min_idx\]\[1\], copied\[min_idx\]\[0\]) => min_idx = j\] -> \[j += 1\] -> (j < n?)

### Chạy tay trên 5 mặt hàng mẫu

Khởi tạo: \[\["Cải ngọt", 18000\], \["Cà chua", 25000\], \["Hành lá", 8000\], \["Khoai tây", 32000\], \["Cà rốt", 22000\]\]

* **Sau lượt i = 0** (min_idx = 2, đổi với 0): \[\["Hành lá", 8000\], \["Cà chua", 25000\], \["Cải ngọt", 18000\], \["Khoai tây", 32000\], \["Cà rốt", 22000\]\]
* **Sau lượt i = 1** (min_idx = 2, đổi với 1): \[\["Hành lá", 8000\], \["Cải ngọt", 18000\], \["Cà chua", 25000\], \["Khoai tây", 32000\], \["Cà rốt", 22000\]\]
* **Sau lượt i = 2** (min_idx = 4, đổi với 2): \[\["Hành lá", 8000\], \["Cải ngọt", 18000\], \["Cà rốt", 22000\], \["Khoai tây", 32000\], \["Cà chua", 25000\]\]
* **Sau lượt i = 3** (min_idx = 4, đổi với 3): \[\["Hành lá", 8000\], \["Cải ngọt", 18000\], \["Cà rốt", 22000\], \["Cà chua", 25000\], \["Khoai tây", 32000\]\]

## 4. Số phép so sánh

* Với n mặt hàng, số phép so sánh khóa luôn là:

  $$
  \sum_{i=0}^{n-2} (n - 1 - i) = \frac{n(n - 1)}{2} \in \Theta(n^2)
  $$
* **Vì sao vẫn tốn như nhau dù bảng đã gần xếp xong?** Selection sort không có điều kiện dừng sớm: ở mỗi lượt i, vòng lặp j luôn quét hết đoạn \[i + 1, n - 1\] để đảm bảo không bỏ sót phần tử nhỏ hơn ở cuối danh sách.

## 5. Chép từng cặp

Nếu chỉ chép list ngoài (copied = list(items) hoặc items\[:\]), các phần tử bên trong vẫn trỏ tới cùng list \[tên, giá\] với items. Khi người dùng gọi update_price() (hoặc sửa giá sau khi đã lấy bảng xếp), giá trên bảng đã xếp trước đó cũng bị thay đổi theo, làm sai lệch lịch sử/hiển thị. Chép từng cặp row\[:\] tách biệt hoàn toàn các bản ghi.
