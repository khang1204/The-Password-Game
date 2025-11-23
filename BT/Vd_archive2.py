import shutil
archive_name = 'sample_dir_archive.zip'
extract_dir = '/extracted_data'
shutil.unpack_archive(archive_name, extract_dir, format='zip')
print(f"Archive '{archive_name} extracted to '{extract_dir} successfully")
