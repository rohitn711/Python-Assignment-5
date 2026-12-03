# Q07: Write a program to count the total number of lines in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

total_lines = len(lines)
print(f"Total number of lines in sample.txt: {total_lines}")
