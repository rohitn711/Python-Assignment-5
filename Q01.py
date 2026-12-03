# Q01: Write a Python program to open an existing text file in read mode and display its contents.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

print("Contents of sample.txt:")
print(contents, end="")
