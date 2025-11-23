import zipfile
zip_path = "d:\Python3m2\Python3M2\folder_example"
with zipfile.ZipFile(zip_path, 'r') as zipf:
    file_list = zipf.namelist()
    
    # In ra danh sách
    print("Các file trong file.zip:")
    for file_name in file_list:
        print(file_name)
