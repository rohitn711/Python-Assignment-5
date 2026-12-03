# Q11: Write a program to create a new text file and write a welcome message into it.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q11.txt")

welcome_message = "Welcome to Python File Handling!\nHave a great time learning Python.\n"

with open(file_path, "w", encoding="utf-8") as file:
    file.write(welcome_message)

print("Created demo_q11.txt and wrote the welcome message.")
with open(file_path, "r", encoding="utf-8") as file:
    print("File contents:")
    print(file.read(), end="")
