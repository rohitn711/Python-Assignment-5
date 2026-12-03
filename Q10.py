# Q10: Write a program to display the contents of a file in reverse order of lines.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

print("Contents of sample.txt in reverse order of lines:")
for line in reversed(lines):
    print(line.rstrip())
