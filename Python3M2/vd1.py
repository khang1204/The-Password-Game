import re

# Ví dụ văn bản
text = "Chào bạn, đây là một văn bản mẫu với các số 12345.a"

# Ví dụ khớp ký tự đơn
pattern = "a"  # Chúng ta tìm ký tự 'a'

# Tìm tất cả các lần xuất hiện của 'a' trong văn bản
matches = re.findall(pattern, text)

print("Các ký tự 'a' tìm thấy:", matches)
