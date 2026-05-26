# code triển khai
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    lua_chon = input("Nhập lựa chọn của bạn: ")
    if not lua_chon.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    lua_chon = int(lua_chon)
    if lua_chon == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")

            for i in range(len(order_list)):
                print(f"{i + 1}. {order_list[i]}")
    elif lua_chon == 2:
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            lua_chon_con = input("Nhập lựa chọn của bạn: ")
            if not lua_chon_con.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                continue
            lua_chon_con = int(lua_chon_con)

            if lua_chon_con == 1:
                ma_don = input("Nhập mã đơn hàng: ").strip().upper()

                trang_thai = input("Nhập trạng thái đơn hàng: ").strip().upper()

                don_hang_moi = ma_don + " - " + trang_thai

                order_list.append(don_hang_moi)

                print("Thêm đơn hàng thành công!")

            elif lua_chon_con == 2:
                vi_tri = input("Nhập vị trí cần sửa: ")

                if not vi_tri.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                vi_tri = int(vi_tri)

                if vi_tri < 1 or vi_tri > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                ma_don_moi = input("Nhập mã đơn hàng mới: ").strip().upper()

                trang_thai_moi = input("Nhập trạng thái mới: ").strip().upper()

                don_hang_cap_nhat = ma_don_moi + " - " + trang_thai_moi

                order_list[vi_tri - 1] = don_hang_cap_nhat

                print("Cập nhật đơn hàng thành công!")

            elif lua_chon_con == 3:
                vi_tri = input("Nhập vị trí cần xóa: ")

                if not vi_tri.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                vi_tri = int(vi_tri)

                if vi_tri < 1 or vi_tri > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                don_hang_xoa = order_list.pop(vi_tri - 1)

                print("Đã xóa đơn hàng:")
                print(don_hang_xoa)

            elif lua_chon_con == 4:
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    elif lua_chon == 3:
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        for don_hang in order_list:
            parts = don_hang.split(" - ")

            trang_thai = parts[1]

            if trang_thai == "PENDING":
                pending_count += 1

            elif trang_thai == "DELIVERING":
                delivering_count += 1

            elif trang_thai == "COMPLETED":
                completed_count += 1

            elif trang_thai == "CANCELLED":
                cancelled_count += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")

        print(f"PENDING: {pending_count}")

        print(f"DELIVERING: {delivering_count}")

        print(f"COMPLETED: {completed_count}")

        print(f"CANCELLED: {cancelled_count}")

        print(f"Tổng số đơn hàng: {len(order_list)}")

    elif lua_chon == 4:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")