try:
    f = open("file.txt","r")
    data = f.read()
except FileNotFoundError:
    print("File khong ton tai!")
finally FileNotFoundError:
    print("File khong ton tai")