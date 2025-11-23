import re
text = "Python is fun"

match1 = re.match("Python", text)
match2 = re.match("fun", text)

print(match1.group() if match1 else None)  #  Output: Python
print(match2.group() if match2 else None)  #  Output: None
