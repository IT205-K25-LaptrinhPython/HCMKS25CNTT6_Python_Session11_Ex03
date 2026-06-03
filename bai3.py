# Phân tích Input / Output
# Dữ liệu đầu vào (Input):
# - Lựa chọn menu (choice): Kiểu chuỗi (String), nhận từ bàn phím để tránh lỗi crash khi nhập sai định dạng.
# - Mã sản phẩm (product_id): Kiểu chuỗi (String), nhận từ bàn phím ở các chức năng 2, 3, 4.
# - Tên sản phẩm (product_name): Kiểu chuỗi (String).
# - Giá bán (price) & Số lượng (quantity): Chuỗi số nguyên dương, được kiểm tra tính hợp lệ và ép kiểu sang int.
# Dữ liệu đầu ra mong đợi (Output):
# - Giao diện Text-based Console liên tục hiển thị Menu quản lý.
# - Chức năng 1: Xuất ra Console danh sách sản phẩm định dạng theo dòng hoặc thông báo trống.
# - Chức năng 2, 3, 4: Thông báo thao tác thành công hoặc báo lỗi nếu dữ liệu/mã sản phẩm không hợp lệ (trùng lặp, không tồn tại).
# - Bẫy: Thông báo cảnh báo nếu nhập sai menu hoặc sai định dạng số lượng/giá bán.

# Đề xuất giải pháp
# Cấu trúc điều khiển và Vòng lặp:
# - Sử dụng vòng lặp vô hạn `while True` để chương trình chạy liên tục cho đến khi chọn chức năng 5 (Thoát).
# - Sử dụng `match-case` để phân luồng điều khiển menu, giúp code gọn gàng và dễ đọc hơn if-elif-else. Bắt lỗi menu bằng `case _:`.
# Các hàm và phương thức xử lý (Data Manipulation):
# - Chuẩn hóa mã sản phẩm: Dùng `.strip().upper()` để xóa khoảng trắng hai đầu và viết hoa.
# - Kiểm tra dữ liệu số: Dùng vòng lặp con `while True` kết hợp phương thức `.isdigit()` để bắt buộc người dùng nhập đúng số nguyên dương cho giá và số lượng, không sử dụng try-except.
# - Quản lý danh sách: Sử dụng vòng lặp `for` để duyệt qua danh sách các dictionary. Sử dụng biến cờ (flag) để theo dõi xem sản phẩm có tồn tại hay không.
# - Thêm/Cập nhật/Xoá: Dùng `.append()` để thêm dictionary mới, gán lại giá trị key để cập nhật, và dùng `.remove()` để xóa dictionary khỏi list.

# Thiết kế thuật toán (Pseudocode)
# KHỞI TẠO product_list với 3 sản phẩm (dictionary) ban đầu
# BẮT ĐẦU VÒNG LẶP VÔ HẠN:
#     IN RA Menu 5 chức năng
#     NHẬN choice
#     KIỂM TRA choice BẰNG MATCH-CASE:
#         TRƯỜNG HỢP "1":
#             NẾU product_list rỗng: IN RA thông báo trống
#             NGƯỢC LẠI: DUYỆT order_list BẰNG enumerate và IN thông tin sản phẩm
#         TRƯỜNG HỢP "2":
#             NHẬP raw_id VÀ CHUẨN HOÁ thành product_id
#             KIỂM TRA trùng lặp: NẾU trùng IN RA "Mã sản phẩm bị trùng!"
#             NẾU KHÔNG TRÙNG:
#                 NHẬP product_name
#                 LẶP NHẬP price ĐẾN KHI HỢP LỆ (lớn hơn 0 và là số)
#                 LẶP NHẬP quantity ĐẾN KHI HỢP LỆ (lớn hơn 0 và là số)
#                 THÊM dictionary mới VÀO product_list
#         TRƯỜNG HỢP "3":
#             NHẬP raw_id VÀ CHUẨN HOÁ thành product_id
#             TÌM product_id TRONG product_list:
#                 NẾU TÌM THẤY:
#                     NHẬN product_name mới
#                     LẶP NHẬP price mới ĐẾN KHI HỢP LỆ
#                     LẶP NHẬP quantity mới ĐẾN KHI HỢP LỆ
#                     CẬP NHẬT dictionary
#                 NẾU KHÔNG TÌM THẤY: IN RA "Không tìm thấy mã sản phẩm cần cập nhật!"
#         TRƯỜNG HỢP "4":
#             NHẬP raw_id VÀ CHUẨN HOÁ thành product_id
#             TÌM product_id TRONG product_list:
#                 NẾU TÌM THẤY: XOÁ sản phẩm KHỎI product_list
#                 NẾU KHÔNG TÌM THẤY: IN RA "Không tìm thấy mã sản phẩm cần xoá!"
#         TRƯỜNG HỢP "5":
#             IN RA "Thoát chương trình"
#             THOÁT VÒNG LẶP CHÍNH (Break)
#         TRƯỜNG HỢP MẶC ĐỊNH:
#             IN RA "Lựa chọn không hợp lệ, vui lòng nhập lại!"

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            if len(product_list) == 0:
                print("\nDanh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, p in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")
        
        case "2":
            print("\n--- THÊM SẢN PHẨM MỚI ---")
            product_id = input("- Nhập mã sản phẩm: ").strip().upper()
            
            is_duplicate = False
            for p in product_list:
                if p["product_id"] == product_id:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Lỗi: Mã sản phẩm bị trùng!")
            else:
                product_name = input("- Nhập tên sản phẩm: ")
                
                while True:
                    price_str = input("- Nhập giá sản phẩm: ")
                    if price_str.isdigit() and int(price_str) > 0:
                        price = int(price_str)
                        break
                    print("Lỗi: Giá không hợp lệ (Phải là số nguyên dương).")
                
                while True:
                    quantity_str = input("- Nhập số lượng sản phẩm: ")
                    if quantity_str.isdigit() and int(quantity_str) > 0:
                        quantity = int(quantity_str)
                        break
                    print("Lỗi: Số lượng không hợp lệ (Phải là số nguyên dương).")
                
                product_list.append({
                    "product_id": product_id,
                    "product_name": product_name,
                    "price": price,
                    "quantity": quantity
                })
                print("Thông báo: Thêm sản phẩm thành công!")
                
        case "3":
            print("\n--- CẬP NHẬT SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
            found_product = None
            for p in product_list:
                if p["product_id"] == product_id:
                    found_product = p
                    break
            
            if found_product is None:
                print("Lỗi: Không tìm thấy mã sản phẩm cần cập nhật!")
            else:
                print(f"Đang cập nhật cho sản phẩm: {found_product['product_name']}")
                found_product['product_name'] = input("- Nhập tên sản phẩm mới: ")
                
                while True:
                    price_str = input("- Nhập giá sản phẩm mới: ")
                    if price_str.isdigit() and int(price_str) > 0:
                        found_product['price'] = int(price_str)
                        break
                    print("Lỗi: Giá không hợp lệ (Phải là số nguyên dương).")
                
                while True:
                    quantity_str = input("- Nhập số lượng tồn kho mới: ")
                    if quantity_str.isdigit() and int(quantity_str) > 0:
                        found_product['quantity'] = int(quantity_str)
                        break
                    print("Lỗi: Số lượng không hợp lệ (Phải là số nguyên dương).")
                    
                print("Thông báo: Cập nhật sản phẩm thành công!")

        case "4":
            print("\n--- XÓA SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            
            flag = False
            for p in product_list:
                if p["product_id"] == product_id:
                    product_list.remove(p)
                    flag = True
                    break
            
            if flag == False:
                print("Lỗi: Không tìm thấy mã sản phẩm cần xoá!")
            else:
                print("Thông báo: Đã xóa sản phẩm thành công!")
                
        case "5":
            print("Thoát chương trình.")
            break
            
        case _:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại!")