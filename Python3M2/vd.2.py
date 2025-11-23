import re

text = "Có 3 con mèo, 7 con chó và 12 con cá trong nhà."
numbers = re.findall(r"\d+", text)
print(numbers)

import re

sentence = "Python is difficult, but Python is powerful."
result = re.sub(r"Python", "Java", sentence)
print(result)

import re

text = "Hello World"
match = re.search(r"hello", text, re.I)  # re.I = ignore case

if match:
    print("Tìm thấy:", match.group())
else:
    print("Không tìm thấy")
