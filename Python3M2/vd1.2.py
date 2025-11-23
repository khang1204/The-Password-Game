import re 
text = 'Hello\nWorld'
pattern = r'Hello.World'
match = re.search(pattern,text,re.S)
if match:
  print('Pattern matched',match.group())
else:
  print('Match not found')