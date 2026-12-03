# Q38: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
source_path = os.path.join(base_dir, "sample.txt")
destination_path = os.path.join(base_dir, "demo_q38_upper.txt")

with open(source_path, "r", encoding="utf-8") as source_file:
    contents = source_file.read()

upper_contents = contents.upper()

with open(destination_path, "w", encoding="utf-8") as destination_file:
    destination_file.write(upper_contents)

print("Converted sample.txt to uppercase and saved to demo_q38_upper.txt:")
with open(destination_path, "r", encoding="utf-8") as destination_file:
    print(destination_file.read(), end="")
