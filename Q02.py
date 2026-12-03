# Q02: Write a program to read the entire contents of a file using the read() function.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    entire_content = file.read()

print("Full file content using read():")
print(entire_content, end="")
