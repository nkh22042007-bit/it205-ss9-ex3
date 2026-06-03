order_list = ["GE001", "GE002", "GE003"]

while True:
    try:
        user_choice = int(input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Mời bạn nhập vào lựa chọn: """))
        
        # ko được để trống
        if not user_choice:
            print("không được để trống!")
            continue
        
        match user_choice:
            case 1:
                if len(order_list) == 0:
                    print("Danh sách đơn hàng hiện đang trống")
                else:
                    for position, order in enumerate(order_list, start=1):
                        print(f"{position}. {order}")
            case 2:
                # *** Chức năng 2: Thêm đơn hàng mới
                new_product_id = input("Mời bạn nhập mã đơn hàng mới: ").strip().upper()
                
                # thêm vào cuối order_list
                order_list.append(new_product_id)
                print(f"Thêm sản phẩm: {new_product_id} thành công!")
                
            case 3:
                # *** Chức năng 3: Xóa đơn hàng theo mã
                delete_product_id = input("Mời bạn nhập vào mã đơn hàng cần xóa: ").strip().upper()
                
                if delete_product_id in order_list:
                    order_list.remove(delete_product_id)
                    print(f"Xóa thành công đơn hàng: {delete_product_id}")
                else:
                    print("Không tìm thấy mã đơn hàng cần xóa.")
            case 4:
                print("ĐÃ THOÁT CHƯƠNG TRÌNH")
                break
            case _:
                print("nhập sai!")
        
    except ValueError:
        print("Không được nhập vào cái khác nha")