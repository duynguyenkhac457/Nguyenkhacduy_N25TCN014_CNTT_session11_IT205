product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]
while True:
    print("=== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY ===")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập chức năng: ")

    match(choice):
        case "1":
            if not product_list:
                print("Danh sách rỗng!!!")
            else:
                print("Danh sách sản phẩm hiện tại:")
                print("-" * 125)

                for product in product_list:
                    if product["quantity"] > 5:
                        status = "Còn hàng"
                    elif product["quantity"] == 0:
                        status = "Hết hàng"
                    else:
                        status = "Sắp hết hàng"

                    print(
                        f'Mã SP: {product["product_id"]:<5} | '
                        f'Tên SP: {product["product_name"]:<15} | '
                        f'Giá: {product["price"]:<15} | '
                        f'Số lượng: {product["quantity"]:<10} | '
                        f'Đã bán: {product["sold"]:<5} | '
                        f'Trạng thái: {status}'
                    )
                    print("-" * 125)

        case "2":
            found = False
            sell_product = input("Nhập mã sản phẩm khách muốn mua: ")
            sell_product = sell_product.strip().upper()

            for product in product_list:
                if product["product_id"] == sell_product:
                    found = True
                    quantity_buy = int(input("Nhập số lượng khách hàng mua: "))
                    if quantity_buy <= 0:
                        print("Số lượng không hợp lệ")
                    elif quantity_buy > product["quantity"]:
                        print("Số lượng hàng không đủ")
                    else:
                        product["quantity"] -= quantity_buy
                        product["sold"] += quantity_buy
                        print("Bán hàng thành công!")
                break
            if not found:
                print("Không tìm thấy mã sản phẩm")


        case "3":
            add_id_product = input("Nhập mã sản phẩm cần nhập thêm: ")
            add_id_product = add_id_product.strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == add_id_product:
                    found = True
                    
                    add_quantity_product = int(input("Nhập số lượng sản phẩm: "))
                    if add_quantity_product < 0:
                        print("Số lượng không hợp lệ")
                    else:
                        product["quantity"] += add_quantity_product
                        print("Đã thêm thành công!!!")
                    break
            if not found:
                print("Không tìm thấy mã sản phẩm!!!")


        case "4":

            has_revenue = False
            total_revenue = 0
            max_sold = 0
            best_seller = ""
            index = 1
            print("===== BÁO CÁO DOANH THU =====")
            print("-"*60)
            for product in  product_list:
                if product["sold"] > 0:
                    has_revenue = True
                    revenue = product["price"] * product["sold"]
                    total_revenue += revenue

                    print(
                        f"{index}. {product["product_name"]:<15} | "
                        f"Đã bán: {product["sold"]:<5} | "
                        f"Doanh thu: {revenue}"
                    )
                    print("-"*60)

                    if product["sold"] > max_sold:
                        max_sold = product["sold"]
                        best_seller = product["product_name"]

                    index += 1

            if not has_revenue:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("-" * 50)
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller}")

                
        case "5":
            print("Đã thoát chương trình")
            break
        case _:
            print("Không hợp lệ!!")