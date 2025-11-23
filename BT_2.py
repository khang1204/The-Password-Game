try:
    username = input("Nhập username: ")
    password = input("Nhập password: ")

    if username == "" or password == "":
        raise ValueError("Không được để trống!")

    if len(password) < 6:
        raise Exception("Mật khẩu quá ngắn!")

    print("Đăng nhập thành công!")

except ValueError as ve:
    print("Lỗi:", ve)

except Exception as e:
    print("Lỗi:", e)

finally:
    print("Kết thúc quá trình đăng nhập")
