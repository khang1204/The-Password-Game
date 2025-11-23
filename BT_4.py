
from datetime import datetime

try:
    tuoi = int(input("Nhập tuổi: "))

    if tuoi < 0 or tuoi > 120:
        raise ValueError("Tuổi không hợp lệ!")

    nam_hien_tai = datetime.now().year
    nam_sinh = nam_hien_tai - tuoi
    print("Năm sinh của bạn là:", nam_sinh)

except ValueError as ve:
    print("Lỗi:", ve)
