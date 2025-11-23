import shutil
soucre_directory = '.spample_dir'
archive_anme = 'sample_dir_archive'
shutil.make_archive(archive_anme,'zip',
soucre_directory)
print(f"Archive '{archive_anme}.zip',created successsfully" )
