import zipfile
with zipfile.ZipFile('Taileinnen.zip','r') as zip_file:
    file_to_keep = [name for name in zip_file.namelist()]
    if name != ['d:\Python3m2\Python3M2\file1.txt']
    with zipfile.ZipFile('Taileinnen.zip''w') as new_zip_file:
        for name in file_to_keep:
            data = zip_file.read(name)
            new_zip_file.writestr(name , data)
print("Da tao taileinnen.zip,ma khong co"'d:\Python3m2\Python3M2\file1.txt')