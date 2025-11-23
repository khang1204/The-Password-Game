import zipfile
archive_name = "example.zip"
file_to_extract = "file1.txt"
with zipfile.ZipFile(archive_name,'r') as zip_file:
    zip_file.extract(file_to_extract, path ='extract_files')
print('File extracted successfully')
