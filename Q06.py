# Q06: Write a program to count the total number of characters in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

total_characters = len(contents)
print(f"Total number of characters in sample.txt: {total_characters}")
