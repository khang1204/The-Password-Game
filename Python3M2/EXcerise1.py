import re
password_pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()])[A-Za-z\d!@#$%^&*()]{8,}$'

while True:
    password = input("Nhập mật khẩu: ")
    if re.match(password_pattern, password):
        print("mat khau k hop le")
        break
    else:
        print("mat khau k hop le moi nhap lai")