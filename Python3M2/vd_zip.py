import zipfile,pyzipper
with zipfile.ZipFile('Tailieunen.zip','w') as zip_file:
    zip_file.write('d:/Python3m2/Python3M2/file1.txt')
    zip_file.write('d:/Python3m2/Python3M2/file2.csv')
    zip_file.write('d:/Python3m2/Python3M2/file3.json')
    zip_file.write('d:/Python3m2/Python3M2/file4.png')
password = b"1234"
with pyzipper.AESZipFile("Taileinen.zip","w",compression=pyzipper.ZIP_DEFLATED,encryption=pyzipper.WZ_AES) as zipf:
    zipf.setpassword(password)
    zipf.write('d:/Python3m2/Python3M2/file1.txt')
    zipf.write('d:/Python3m2/Python3M2/file2.csv')
    zipf.write('d:/Python3m2/Python3M2/file3.json')
    zipf.write('d:/Python3m2/Python3M2/file4.png')
print("Đã nén thành cong ")


