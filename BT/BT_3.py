try:
    a = float(input("Nhập số a: "))
    b = float(input("Nhập số b: "))
    kq = a / b
    print("Kết quả =", kq)

except Exception as e:
    print("Có lỗi xảy ra!")
    with open("error_log.txt", "a", encoding="utf-8") as f:
        f.write(str(e) + "\n")
