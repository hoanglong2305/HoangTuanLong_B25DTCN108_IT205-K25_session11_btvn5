# input: nhập case menu, id sản phẩm bán, id sản phẩm muốn đổi /trả, giá sản phẩm được giảm giá, id sản phẩm muốn thêm...
# output: danh sách sản phẩm, kết quả bán sản phẩm, sản phẩm được giảm giá, sản phẩm được đổi trả, sản phẩm muốn thêm, thông báo kết thúc chương trình

# giải pháp: sử dụng dict, validate các dữ liệu để tránh bẫy dữ liệu,...
# luồng chương trình: nhập case mene --> id và số lượng sản phẩm bán --> kết quả xử lí đổi trả --> giá được áp dụng giảm giá --> kết quả hàng được nhập thêm --> hiển thị báo cáo doanh thu

products = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n====== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY ======")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách")
    print("3. Xử lý đổi trả")
    print("4. Áp dụng giảm giá")
    print("5. Nhập thêm hàng")
    print("6. Thoát")
    
    choice_input = input("Nhập lựa chọn của bạn (1-6): ").strip()
    
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    menu_choice = int(choice_input)
    
    match menu_choice:
        case 1:
            if len(products) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                index = 1
                for product in products:
                    current_stock = product["quantity"]
                    
                    if current_stock == 0:
                        stock_status = "Hết hàng"
                    elif current_stock <= 5:
                        stock_status = "Sắp hết hàng"
                    else:
                        stock_status = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Đổi trả: {product['returned']} | Giảm giá: {product['discount']}% | Trạng thái: {stock_status}")
                    index += 1
                    
        case 2:
            search_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            
            matched_product = None
            for product in products:
                if product["product_id"] == search_id:
                    matched_product = product
                    break
                    
            if matched_product is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue
                
            sale_quantity_input = input("Nhập số lượng khách mua: ").strip()
            
            if not sale_quantity_input.isdigit():
                print("Số lượng mua không hợp lệ")
                continue
                
            sale_quantity = int(sale_quantity_input)
            if sale_quantity <= 0:
                print("Số lượng mua không hợp lệ")
                continue
                
            if sale_quantity > matched_product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue
                
            matched_product["quantity"] -= sale_quantity
            matched_product["sold"] += sale_quantity
            
            final_price = matched_product["price"] * (100 - matched_product["discount"]) / 100
            total_payment = int(final_price * sale_quantity)
            
            print(f"Bán hàng thành công! Số tiền cần thanh toán: {total_payment}")
            
        case 3:
            search_id = input("Nhập mã sản phẩm khách đổi trả: ").strip().upper()
            
            matched_product = None
            for product in products:
                if product["product_id"] == search_id:
                    matched_product = product
                    break
                    
            if matched_product is None:
                print("Không tìm thấy sản phẩm cần đổi trả")
                continue
                
            return_quantity_input = input("Nhập số lượng đổi/trả: ").strip()
            
            if not return_quantity_input.isdigit():
                print("Số lượng đổi trả không hợp lệ")
                continue
                
            return_quantity = int(return_quantity_input)
            if return_quantity <= 0:
                print("Số lượng đổi trả không hợp lệ")
                continue
                
            if return_quantity > matched_product["sold"]:
                print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                continue
                
            matched_product["sold"] -= return_quantity
            matched_product["quantity"] += return_quantity
            matched_product["returned"] += return_quantity
            
            final_price = matched_product["price"] * (100 - matched_product["discount"]) / 100
            refund_amount = int(final_price * return_quantity)
            
            print(f"Xử lý đổi trả thành công! Số tiền hoàn lại: {refund_amount}")
            
        case 4:
            search_id = input("Nhập mã sản phẩm áp dụng giảm giá: ").strip().upper()
            
            matched_product = None
            for product in products:
                if product["product_id"] == search_id:
                    matched_product = product
                    break
                    
            if matched_product is None:
                print("Không tìm thấy mã sản phẩm yêu cầu")
                continue
                
            discount_input = input("Nhập phần trăm giảm giá (0-70): ").strip()
            
            if not discount_input.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue
                
            discount_percentage = int(discount_input)
            if discount_percentage < 0 or discount_percentage > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue
                
            matched_product["discount"] = discount_percentage
            print("Cập nhật phần trăm giảm giá thành công!")
            
        case 5:
            search_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            
            matched_product = None
            for product in products:
                if product["product_id"] == search_id:
                    matched_product = product
                    break
                    
            if matched_product is None:
                print("Không tìm thấy mã sản phẩm yêu cầu")
                continue
                
            import_quantity_input = input("Nhập số lượng nhập thêm: ").strip()
            
            if not import_quantity_input.isdigit():
                print("Số lượng nhập kho không hợp lệ")
                continue
                
            import_quantity = int(import_quantity_input)
            if import_quantity <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue
                
            matched_product["quantity"] += import_quantity
            print("Nhập hàng vào kho thành công!")
            
        case 6:
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")