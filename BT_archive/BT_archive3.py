import shutil
import os

zip_path = r"d:\Python3m2\Scratch (1).zip"
extract_folder = r"restored_project"


os.makedirs(extract_folder, exist_ok=True)

shutil.unpack_archive(zip_path, extract_folder)
print(f"Đã giải nén {zip_path} vào {extract_folder}")
