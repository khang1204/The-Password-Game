import math

try:
    num = float(input("Nhập số cần tính căn bậc 2: "))
    
    if num < 0:
        raise Exception("Không thể lấy căn số âm!")
    
    result = math.sqrt(num)
    print(f"Căn bậc 2 = {result}")

except ValueError:
    print("Lỗi: Bạn phải nhập số!")
except Exception as e:
    print("Lỗi:", e)
finally:
    print("Kết thúc chương trình")
