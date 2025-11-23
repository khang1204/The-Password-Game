import tkinter as tk
from tkinter import PhotoImage
import pygame
import string


# KHỞI TẠO ÂM THANH

pygame.mixer.init()

def play_sound(file):
    pygame.mixer.Sound(file).play()



# MÀN HÌNH CHỌN NHÂN VẬT

def open_character_select():
    select = tk.Toplevel()
    select.title("Chọn nhân vật")
    select.geometry("600x350")
    select.configure(bg="#eef2ff")

    tk.Label(select, text="CHỌN NHÂN VẬT", font=("Georgia", 18, "bold"),
             bg="#eef2ff").pack(pady=10)

    frame = tk.Frame(select, bg="#eef2ff")
    frame.pack()

    # Tải ảnh nhân vật
    img1 = PhotoImage(file="char1.png")
    img2 = PhotoImage(file="char2.png")
    img3 = PhotoImage(file="char3.png")

    def choose_character(name, soundfile):
        play_sound(soundfile)
        select.destroy()
        open_main_game(name)

    tk.Button(frame, image=img1, command=lambda: choose_character("char1", "char1.wav"),
              borderwidth=0).grid(row=0, column=0, padx=20)
    tk.Button(frame, image=img2, command=lambda: choose_character("char2", "char2.wav"),
              borderwidth=0).grid(row=0, column=1, padx=20)
    tk.Button(frame, image=img3, command=lambda: choose_character("char3", "char3.wav"),
              borderwidth=0).grid(row=0, column=2, padx=20)

    # Giữ ảnh không bị xoá
    select.mainloop()


# ==============================
# GAME CHÍNH – THE PASSWORD GAME
# ==============================
def open_main_game(character_name):
    root = tk.Toplevel()
    root.title(f"The Password Game - Nhân vật: {character_name}")
    root.geometry("500x420")
    root.configure(bg="#fdf8e4")

    tk.Label(root, text="* The Password Game", font=("Georgia", 18, "bold"),
             bg="#fdf8e4").pack(pady=5)
    tk.Label(root, text=f"Nhân vật bạn chọn: {character_name}",
             font=("Georgia", 11), bg="#fdf8e4").pack()
    tk.Label(root, text="Please choose a password",
             font=("Georgia", 12), bg="#fdf8e4").pack()

    # Input + Đếm ký tự
    frame_input = tk.Frame(root, bg="#fdf8e4")
    frame_input.pack(pady=15)

    entry_password = tk.Entry(frame_input, width=30, font=("Georgia", 12))
    entry_password.pack(side="left", padx=5)

    length_label = tk.Label(frame_input, text="0",
                            font=("Georgia", 12), bg="#fdf8e4")
    length_label.pack(side="left")

    # Frame rule
    frame_rules = tk.Frame(root, bg="#fdf8e4")
    frame_rules.pack()

    rule_labels = {}
    rule_list = [
        "Ít nhất một chữ hoa",
        "Ít nhất một số",
        "Ít nhất một ký tự đặc biệt",
        "Tổng các số phải bằng 25",
        "Không chứa từ 'password'",
    ]

    for rule in rule_list:
        lb = tk.Label(frame_rules, text=f"✖ {rule}", fg="red", bg="#f8d7da",
                      font=("Georgia", 10), width=40, anchor="w",
                      padx=10, pady=3)
        lb.pack(pady=2, fill="x")
        rule_labels[rule] = lb

    # Hàm kiểm tra mật khẩu
    def check_rules(event=None):
        password = entry_password.get()
        length_label.config(text=str(len(password)))

        rules = {
            "Ít nhất một chữ hoa": any(c.isupper() for c in password),
            "Ít nhất một số": any(c.isdigit() for c in password),
            "Ít nhất một ký tự đặc biệt": any(c in string.punctuation for c in password),
            "Tổng các số phải bằng 25":
                sum(int(c) for c in password if c.isdigit()) == 25,
            "Không chứa từ 'password'": "password" not in password.lower(),
        }

        for rule, label in rule_labels.items():
            if rules[rule]:
                label.config(text=f"✔ {rule}", fg="green", bg="#d4edda")
            else:
                label.config(text=f"✖ {rule}", fg="red", bg="#f8d7da")

    entry_password.bind("<KeyRelease>", check_rules)

    root.mainloop()


# CHẠY CHƯƠNG TRÌNH BẮT ĐẦU
open_character_select()
