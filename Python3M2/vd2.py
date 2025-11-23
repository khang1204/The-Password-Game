import re

# Ví dụ văn bản chứa các ký tự đặc biệt
text = "This is a sample sentence with a dot (.) and asterisk (*) and backslash (\\)."

# Tìm kiếm dấu chấm (.) và dấu sao (*) như các ký tự thông thường
pattern = r"\."  # Dấu chấm phải được thoát với \.
pattern2 = r"\*"  # Dấu sao phải được thoát với \.

# Tìm các lần xuất hiện của dấu chấm và dấu sao
matches_dot = re.findall(pattern, text)
matches_asterisk = re.findall(pattern2, text)

print("Các dấu chấm tìm thấy:", matches_dot)
print("Các dấu sao tìm thấy:", matches_asterisk)
