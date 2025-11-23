import pyzipper
import os

zip_file = r"D:\Python3m2\secure.zip"
extract_folder = r"D:\Python3m2\extracted"

os.makedirs(extract_folder, exist_ok=True)

password = input("Nhập mật khẩu để giải nén: ").encode('utf-8')

with pyzipper.AESZipFile(zip_file, 'r') as zf:
    zf.setpassword(password)
    try:
        zf.extractall(path=extract_folder)
        print(f"Đã giải nén vào {extract_folder}")
    except RuntimeError:
        print("Mật khẩu sai! Không thể giải nén.")
