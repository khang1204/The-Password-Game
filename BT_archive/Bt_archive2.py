import zipfile
import os

zip_path = r"d:\Python3m2\Scratch (1).zip"
extract_folder = "one_file"

os.makedirs(extract_folder, exist_ok=True)

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    print("Danh sách file trong ZIP:")
    for file in zip_ref.namelist():
        print(file)
    found = False
    for file in zip_ref.namelist():
        if file.lower().endswith("video.mp4") and not found:
            zip_ref.extract(file, extract_folder)
            print("Đã giải nén", file)
            found = True
    
    if not found:
        print("Không tìm thấy file video.mp4 trong ZIP.")
