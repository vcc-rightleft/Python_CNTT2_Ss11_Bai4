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
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Mời bạn nhập lựa chọn (1-5): ").strip()
    
    if choice == '1':
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, p in enumerate(product_list, 1):
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")
                
    elif choice == '2':
        sell_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        found_product = None
        
        for p in product_list:
            if p["product_id"] == sell_id:
                found_product = p
                break
                
        if not found_product:
            print("Lỗi: Không tìm thấy mã sản phẩm!")
        else:
            qty_str = input("Nhập số lượng khách mua: ").strip()
            
            if not qty_str.isdigit() or int(qty_str) <= 0:
                print("Lỗi: Số lượng mua không hợp lệ!")
            else:
                sell_qty = int(qty_str)
                if sell_qty > found_product["quantity"]:
                    print(f"Lỗi: Không đủ hàng! Sản phẩm này chỉ còn {found_product['quantity']} chiếc.")
                else:
                    found_product["quantity"] -= sell_qty
                    found_product["sold"] += sell_qty
                    
                    total_price = sell_qty * found_product["price"]
                    print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {total_price}")

    elif choice == '3':
        add_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        found_product = None
        
        for p in product_list:
            if p["product_id"] == add_id:
                found_product = p
                break
                
        if not found_product:
            print("Lỗi: Không tìm thấy mã sản phẩm!")
        else:
            qty_str = input("Nhập số lượng nhập thêm: ").strip()
            
            if not qty_str.isdigit() or int(qty_str) <= 0:
                print("Lỗi: Số lượng nhập không hợp lệ!")
            else:
                add_qty = int(qty_str)
                found_product["quantity"] += add_qty
                print(f"Nhập hàng thành công! Tồn kho mới của {found_product['product_id']} là: {found_product['quantity']}")

    elif choice == '4':
        total_items_sold = sum(p["sold"] for p in product_list)
        
        if total_items_sold == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            best_seller_product = product_list[0]
            
            for index, p in enumerate(product_list, 1):
                revenue = p["price"] * p["sold"]
                total_revenue += revenue
                
                if p["sold"] > best_seller_product["sold"]:
                    best_seller_product = p
                    
                print(f"{index}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")
            
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller_product['product_name']}")

    elif choice == '5':
        print("Thoát chương trình. Hẹn gặp lại!")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")