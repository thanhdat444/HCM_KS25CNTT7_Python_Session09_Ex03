order_list = ["GE001", "GE002", "GE003"]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    print("==================================================")
    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            if (len(order_list) == 0):
                print("Danh sách đơn hàng hiện đang trống.\n")
                break
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
        case "2":
            new_order = input("Nhập đơn hàng mới: ").strip().upper()
            order_list.append(new_order)
            print("Thêm mới đơn hàng thành công")
        case "3":
            del_order = input("Nhập đơn hàng cần xóa: ").strip().upper()
            
            if (del_order in order_list):
                order_list.remove(del_order)
                print("Đã xóa thành công")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa.")
        case "4":
            print("Thoát chương trình")
            break
        case _:
            print("Lỗi: Lựa chọn không hợp lệ")