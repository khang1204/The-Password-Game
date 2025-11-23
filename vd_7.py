try:
    username = input("Nhap ten nguoi dung:")
    if not username:
        raise ValueError("Username bi rong")
    password = input("Nhap mat khau:")
    if not password:
        raise ValueError("password bi rong")
    if len(password) <6:
        raise Exception("Mat khau qua ngan")
    print("Dang nhap thanh cong")
except ValueError as e:
    print("Loi value error:",e)
except Exception as b:
    print("Loi exception:", b)
finally:
    print("Ket thuc chuong trinh")
