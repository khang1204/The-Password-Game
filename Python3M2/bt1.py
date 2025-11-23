import re
import regex

# Danh sách từ ngữ xấu
bad_words = ["ngu", "clm", "ccmm", "dcm", "lol"]

# Các biểu thức regex
command_pattern = r"^/[a-zA-Z0-9\s]+$"
email_pattern = r"(\b0\d{9}\b|\b\d{3}-\d{3}-\d{4}\b|[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})"
bad_word_pattern = re.compile(r"\b(" + "|".join(bad_words) + r")\b", re.IGNORECASE)
uppercase_pattern = regex.compile(r"^[\p{Lu}\s\d!]+$", regex.UNICODE)
replacement = "***"

# Nhập tin nhắn
chat = input("Nhập tin nhắn: ").strip()

# Kiểm tra nếu là lệnh
if re.match(command_pattern, chat):
    print("Lệnh đã được chạy:", chat)

else:
    # Tìm email hoặc số điện thoại
    email_phone = re.findall(email_pattern, chat)
    if email_phone:
        print(" Danh sách email/số điện thoại bị phát hiện:", [e for e in email_phone if e])

    # Thay thế từ ngữ xấu
    filtered_chat = re.sub(bad_word_pattern, replacement, chat)
    if filtered_chat != chat:
        print(" Tin nhắn có chứa từ ngữ xấu (đã lọc):", filtered_chat)
    else:
        print(" Không phát hiện từ ngữ xấu.")

    # Kiểm tra tin nhắn có thể là spam (toàn in hoa)
    if regex.match(uppercase_pattern, chat) and len(chat) > 5:
        print(" Tin nhắn có thể là SPAM (toàn chữ in hoa).")
    else:
        print("Tin nhắn bình thường:", filtered_chat)
