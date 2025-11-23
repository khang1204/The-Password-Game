import re

text = "Hôm nay trời Đẹp. Tôi sẽ Đi học Python ở Aptech."
pattern1 = r'\b[A-ZÀ-Ý][a-zà-ý]*\b'

result1 = re.findall(pattern1, text)
print("Từ viết hoa:", result1)

import re
emails = ["hung.ngo@gmail.com", "teacher@fpt.edu.vn", "user123@yahoo.com"]
pattern2 = r'@([\w\.-]+)'

for email in emails:
    match = re.search(pattern2, email)
    if match:
        print("Tên miền:", match.group(1))


import re
text = "Hôm nay học #Python, mai học #Regex và #MachineLearning"
pattern3 = r'#\w+'

result3 = re.findall(pattern3, text)
print("Hashtags:", result3)



from datetime import datetime
import re
def is_valid_date(date_str):
    try:
        datetime.strptime(date_str, '%d/%m/%Y')
        return True
    except ValueError:
        return False

dates = ['28/09/2025', '31/02/2022', '01/01/2020', 'invalid_date']
date_pattern = r'^(0[1-9]|[12][0-9]|3[01])/' \
              r'(0[1-9]|1[0-2])/' \
              r'(19[0-9]{2}|20[0-9]{2})$'

# Kiểm tra lại với ví dụ
for date in dates:
    if re.match(date_pattern, date):
        print('Ngày đúng định dạng:', date)