import pyzipper
import os

# File cần nén
file_to_zip = r"D:\Python3m2\video.mp4"  
zip_file_name = r"D:\Python3m2\secure.zip"
password = b"123456" 

if not os.path.isfile(file_to_zip):
    print(f"File {file_to_zip} không tồn tại!")
else:
    with pyzipper.AESZipFile(zip_file_name,'w',compression=pyzipper.ZIP_DEFLATED,encryption=pyzipper.WZ_AES) as zf:
        zf.setpassword(password)
        zf.write(file_to_zip, arcname=os.path.basename(file_to_zip))
    print(f"Đã tạo file ZIP {zip_file_name} với mật khẩu.")

