import re
text = "I love Python and regex"
result = re.search("Python", text)
print(result.group())  # Output: Python
