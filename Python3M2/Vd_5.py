try:
    f = open("data.csv","r")
    data = f.read()
    print(data)
except FileNotFoundError:
    print("File không tồn tại")
finally:
    f.close()
