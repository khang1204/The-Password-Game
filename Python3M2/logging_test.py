import logging

def tinh_trung_binh(danh_sach):
    logging.debug("Bắt đầu tính trung bình")
    logging.debug("Danh sách đầu vào: %s", danh_sach)

    tong = sum(danh_sach)
    trung_binh = tong / len(danh_sach)
    logging.info("Đã tính xong trung bình: %.2f", trung_binh)

    if trung_binh > 100:
        logging.error("Giá trị cao bất thường: %.2f", trung_binh)
    elif trung_binh < 0:
        logging.warning("Giá trị trung bình âm: %.2f", trung_binh)
    
    return trung_binh

def main():
    logging.basicConfig(filename='app.log',
        level = logging.DEBUG,
        format = '%(asctime)s - %(levelname)s - %(message)s'
    )
    danh_sach =[5,10,15,20]