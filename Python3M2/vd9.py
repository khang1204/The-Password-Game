import re

# Input text
text = "My phone numbers are 0987654321 and 0912345678."

# Pattern to match: \d+ (tìm tất cả chuỗi gồm chữ số)
pattern = r"\d+"

# Replacement text
replacement = "#"

# Thực hiện thay thế
result = re.sub(pattern, replacement, text)

print(result)
