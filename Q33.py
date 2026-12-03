# Q33: Write a program to count the number of digits and special characters in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

digit_count = 0
special_char_count = 0

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

for ch in contents:
    if ch.isdigit():
        digit_count += 1
    elif not ch.isalpha() and not ch.isspace():
        special_char_count += 1

print(f"Total digits: {digit_count}")
print(f"Total special characters (excluding whitespace): {special_char_count}")
