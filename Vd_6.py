age = int(input("Nhập tuổi: "))
if age < 0 or age > 100:
    raise ValueError("Tuoi khong hop le")
else:
    print("Tuoi =", age)
