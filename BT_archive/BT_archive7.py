import zipfile

zip_path = r"d:\Python3m2\Scratch (1).zip"


file_to_check = input("Nhập tên file cần kiểm tra trong zip: ")

try:
    with zipfile.ZipFile(zip_path, 'r') as zipf:
        file_list = zipf.namelist()
        if file_to_check in file_list:
            print(f"File '{file_to_check}' có tồn tại trong zip.")
        else:
            print(f"File '{file_to_check}' KHÔNG tồn tại trong zip.")
except FileNotFoundError:
    print("File zip không tồn tại!")
