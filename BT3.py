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
    print("=== HỆ THỐNG QUẢN LÍ SẢN PHẨM YODE ===")
    print("1. Hiển thị danh sách sản phâm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chường trình")

    choice = input("Chọn chức năng: ")

    match(choice):
        case "1":
            if not product_list:
                print("Danh sách rỗng!!!")
            else:
                print("Danh sách sản phẩm hiện tại: ")
                for i in range(len(product_list)):
                    print(f"Mã SP: {product_list[i]["product_id"]:<5} | Tên SP: {product_list[i]["product_name"]:<15} | Giá: {product_list[i]["price"]:<15} | Số lượng: {product_list[i]["quantity"]:<10}")
                    print("-"*100)



        case "2":
            id_product = input("Nhập mã sản phẩm: ")
            id_product = id_product.strip().upper()
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == id_product:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("MÃ đã tồn tại, không thể thêm!")
            else:
                name_product = input("Nhập tên sản phẩm: ")
                price_product  = int(input("Nhập Giá sản phẩm: "))
                if price_product < 0:
                    print("Giá sản phẩm không hợp lệ")
                else:
                    quantity_product = int(input("Nhập số lượng sản phẩm: "))
                    if quantity_product < 0:
                        print("Số lượng không hợp lệ!")
                    else:
                        product_list.append({
                        "product_id": id_product,
                        "product_name": name_product,
                        "price":price_product,
                        "quantity": quantity_product
                    })
                    print("Đã thêm thành công!")



        case "3":
            update_product = input("Nhập mã sản phẩm: ")
            found = False
            for product in product_list:
                if product["product_id"] == update_product:
                    found = True
                    new_product = input("Nhập tên sản phẩm mới: ")
                    new_price = int(input("Nhập giá tiền mới: "))
                    if new_price < 0:
                        print("Giá tiền không hợp lệ!")
                    else:
                        new_quantity = int(input("Nhập số lượng mới: "))
                        if new_quantity  < 0:
                            print("Số lượng không hợp lệ!")
                        else: 
                            product["product_name"] = new_product
                            product["price"] = new_price
                            product["quantity"] = new_quantity
                            print("Đã cập nhật thành công!")
                            break
            if not found:
                print("Không tim thấy mã sản phẩm!")



        case "4":
            delete_product = input("Nhập mã sẩn phẩm cần xóa: ")
            delete_product = delete_product.strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == delete_product:
                    product_list.remove(product)
                    found = True
                    print("Đã xóa sản phẩm!")
                    break
            if not found:
                print("Không tim thấy mã sản phẩm!")


        case "5":
            print("Đã thoát chương trình")
            break
        case _:
            print("Không hợp lệ!!!")
