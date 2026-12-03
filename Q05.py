# Q05: Write a program to read all lines of a file using the readlines() function.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

print("Lines list returned by readlines():")
print(lines)
print("\nFormatted lines:")
for index, line in enumerate(lines, start=1):
    print(f"{index}. {line.rstrip()}")
