import zipfile, os

src_zip = r"d:\Python3m2\Scratch (1).zip"

print(os.path.exists(src_zip))

with zipfile.ZipFile(src_zip, 'r') as z:
    print("Mở thành công!")
