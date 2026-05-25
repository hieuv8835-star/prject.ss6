# =========================
# KHỞI TẠO BIẾN TỒN KHO
# =========================
laptop = 0
phone = 0
tablet = 0


# =========================
# HÀM NHẬP SỐ LƯỢNG HỢP LỆ
# =========================
def nhap_so_luong():
    while True:
        try:
            so_luong = int(input("Nhập số lượng: "))
            if so_luong < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                return so_luong
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


# =========================
# VÒNG LẶP MENU
# =========================
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    # =========================
    # 1. BÁO CÁO TỒN KHO
    # =========================
    if choice == "1":
        print("\n--- BÁO CÁO TỒN KHO ---")
        print(f"Laptop: {laptop}")
        print(f"Phone: {phone}")
        print(f"Tablet: {tablet}")

        # Vẽ biểu đồ sao
        print("\n--- BIỂU ĐỒ ---")
        print(f"Laptop ({laptop}): " + "*" * laptop)
        print(f"Phone ({phone}): " + "*" * phone)
        print(f"Tablet ({tablet}): " + "*" * tablet)

    # =========================
    # 2. NHẬP KHO
    # =========================
    elif choice == "2":
        print("\n--- NHẬP KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        item = input("Chọn mặt hàng: ")
        so_luong = nhap_so_luong()

        if item == "1":
            laptop += so_luong
        elif item == "2":
            phone += so_luong
        elif item == "3":
            tablet += so_luong
        else:
            print("Lựa chọn không hợp lệ!")

    # =========================
    # 3. XUẤT KHO
    # =========================
    elif choice == "3":
        print("\n--- XUẤT KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        item = input("Chọn mặt hàng: ")
        so_luong = nhap_so_luong()

        if item == "1":
            if so_luong > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= so_luong

        elif item == "2":
            if so_luong > phone:
                print("Không đủ hàng!")
            else:
                phone -= so_luong

        elif item == "3":
            if so_luong > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= so_luong
        else:
            print("Lựa chọn không hợp lệ!")

    # =========================
    # 4. CẢNH BÁO TỒN KHO THẤP
    # =========================
    elif choice == "4":
        print("\n--- CẢNH BÁO TỒN KHO THẤP ---")

        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")

        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")

        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    # =========================
    # 5. THOÁT
    # =========================
    elif choice == "5":
        print("Thoát chương trình...")
        break

    # =========================
    # LỖI NHẬP
    # =========================
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")