import re
text = "cat, dog, cat"
for match in re.finditer("cat", text):
    print(match.start(), match.group())
#Output:
# 0 cat
# 10 cat
