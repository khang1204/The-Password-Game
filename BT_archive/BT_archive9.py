import zipfile
import os
output = "combined.zip"
with zipfile.ZipFile(output, 'w') as new_zip:
    for zip_name in ['zip1.zip','zip2.zip']:
        with zipfile.ZipFile(zip_name, 'r') as old_zip:
            for file in old_zip.extract(file):
                extracted_path = old_zip.extract(file)
                new_zip.write(extracted_path)
                os.remove(extracted_path)
print("Gop zip thanh cong")