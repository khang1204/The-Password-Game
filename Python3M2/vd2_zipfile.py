import zipfile
with zipfile.ZipFile('d:\Python3m2\Taileinen.zip','r') as zip_file:
    file_list = zip_file.namelist()
    for file_name in file_list:
        print(file_name)
    
    
