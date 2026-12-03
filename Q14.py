# Q14: Write a program to accept text from the user and store it in a file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q14.txt")

user_text = input("Enter text to store in the file: ")

with open(file_path, "w", encoding="utf-8") as file:
    file.write(user_text + "\n")

print("\nStored text in demo_q14.txt:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
