import re
text = "Hello you can speak VIETNAMESE?"
pattern = re.escape(" ")
match = re.findall(pattern, text)
print(match)    