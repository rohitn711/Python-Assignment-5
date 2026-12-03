# Q03: Write a program to read only the first 10 characters from a file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    first_ten_chars = file.read(10)

print(f"First 10 characters: {first_ten_chars!r}")
