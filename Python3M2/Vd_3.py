k = input("Nhap tu")
b = input("Nhap mau")
try:
    j = int(k) / int(b)
    print("Ket qua", j)
except ZeroDivisionError:
    print("Loi so khong duoc = 0")