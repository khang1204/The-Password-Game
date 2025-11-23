import zipfile
with zipfile.ZipFile('taileinen.zip','r') as zip_file:
    zip_file.extractall('File_da_giai_nen')

print("Giai nen thanh cong")