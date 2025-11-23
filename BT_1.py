try:
    so_luong = int(input("Nhập số lượng: "))
    gia = float(input("Nhập giá sản phẩm: "))

    if so_luong < 0 or gia < 0:
        raise Exception("Giá trị không hợp lệ!")

    tong = so_luong * gia
    print("Tổng tiền =", tong)

except ValueError:
    print("Lỗi: bạn phải nhập số!")

