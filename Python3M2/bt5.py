import re

message = input("Nhập tin nhắn: ")
cheat_pattern = re.compile(r"^CHEAT_[A-Za-z0-9]+$")

if re.match(cheat_pattern, message):
    print(re.sub(cheat_pattern, "***CHEAT_BLOCKED***", message))

link_pattern = re.compile(r"(https?:\/\/\S+|www\.\S+|\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b)")
link = re.findall(link_pattern, message)
if len(link) > 0:
    print(re.sub(link_pattern, "[LINK BLOCKED]", message))