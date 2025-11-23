import zipfile
archive_name = "File_nen.zip"
with zipfile.ZipFile(archive_name, 'w') as zipf:
    zipf.write('sample_dir/file1.txt')
    zipf.write('sample_dir/file2.txt')

    zipf.write('directory1')
    zipf.write('directory2')
print('Archive created successfully! with the name:', archive_name)

