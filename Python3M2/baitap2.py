import re

with open('text1.txt','r', encoding='UTF-8') as file:
    doc = file.read()

thaythe = re.sub("An","Huy", doc)

with open('text2.txt','w', encoding='utf-8') as file:
    ghi = file.write(thaythe)

print('da thay the xong')