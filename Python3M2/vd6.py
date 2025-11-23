import re
text = "cat, dog, cat, bird"
print(re.findall("cat", text))  #  ['cat', 'cat']
