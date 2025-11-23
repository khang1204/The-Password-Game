import time
import timeit
from datetime import datetime

print("=== BỘ ĐO HIỆU NĂNG PYTHON ===")
print("1. timeit | 2. datetime | 3. time")
choice = input("Nhập lựa chọn (1/2/3): ")

file_path = input("Nhập đường dẫn file .py chứa code cần đo: ")

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        code = f.read()

    if choice == "1":
        print("\nKẾT QUẢ HIỂN THỊ:")
        print("Đang đo bằng timeit...")
        execution_time = timeit.timeit(code, number=1000)
        print(f"Thời gian trung bình (1000 lần chạy): {execution_time:.6f} giây")

    elif choice == "2":
        print("\nKẾT QUẢ HIỂN THỊ:")
        print("Đang đo bằng datetime...")
        start = datetime.now()
        exec(code)
        end = datetime.now()
        duration = end - start
        print(f"Thời gian thực thi: {duration.total_seconds():.6f} giây")

    elif choice == "3":
        print("\nKẾT QUẢ HIỂN THỊ:")
        print("Đang đo bằng time...")
        start = time.time()
        exec(code)
        end = time.time()
        print(f"Thời gian thực thi: {end - start:.6f} giây")

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1, 2 hoặc 3.")

except FileNotFoundError:
    print("Không tìm thấy file. Vui lòng kiểm tra lại đường dẫn!")
except Exception as e:
    print(f"Lỗi khi chạy chương trình: {e}")
