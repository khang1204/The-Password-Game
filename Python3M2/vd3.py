import re

# Bước 1: Define the Pattern
pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Bước 2: Compile the Regular Expression
regex = re.compile(pattern)

# Bước 3: Apply the Regular Expression
text = "Contact us at support@example.com or marketing@domain.org for more info."
matches = regex.findall(text)

# Bước 4: Process the Matches
print("Email addresses found:", matches)
 