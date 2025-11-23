import os

hoa_don_file = "Filehoadon.txt"
log_file = "error_log.txt"

tong_tien = 0

if not os.path.exists(hoa_don_file):
    print("File không tồn tại → đã tạo file mới.")
    open(hoa_don_file, "w", encoding="utf-8").close()
else:
    with open(hoa_don_file, "r", ) as f, \
         open(log_file, "a") as log:

        for dong in f:
            dong = dong.strip()

            if not dong:    
                continue

            try:
                tensp, sl, gia = dong.split(",")

                soluong = int(sl)
                dongia = int(gia)

                if soluong == 0 or dongia == 0: 
                    raise ZeroDivisionError("Số lượng hoặc đơn giá = 0")

                tien = soluong * dongia
                tong_tien += tien

            except Exception as e:
                log.write(f"Loi dong: {dong} | {type(e).__name__}: {e}\n")
                continue  

print(f"Tổng tiền hoá đơn hợp lệ: {tong_tien} đ")
