import re

text1 = "student@example.com"
text2 = "student@example"

pattern = r"\w+@\w+\.\w+"

match1 = re.fullmatch(pattern, text1)
match2 = re.fullmatch(pattern, text2)

print(match1.group() if match1 else None)  #  Output: student@example.com
print(match2.group() if match2 else None)  #  Output: None
