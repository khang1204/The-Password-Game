import zipfile
import csv

zip_path = r"d:\Python3m2\folder_example.zip"
csv_filename = "data.csv"

with zipfile.ZipFile(zip_path, 'r') as zipf:
    if csv_filename in zipf.namelist():
        with zipf.open(csv_filename) as csvfile:
            reader = csv.reader((line.decode('cp1252', errors='ignore') for line in csvfile))
            for row in reader:
                print(row)
    else:
        print("File CSV không tồn tại trong zip.")
