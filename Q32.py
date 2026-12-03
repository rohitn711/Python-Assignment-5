# Q32: Write a program to count the number of uppercase and lowercase letters in a file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

uppercase_count = 0
lowercase_count = 0

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

for ch in contents:
    if ch.isupper():
        uppercase_count += 1
    elif ch.islower():
        lowercase_count += 1

print(f"Uppercase letters: {uppercase_count}")
print(f"Lowercase letters: {lowercase_count}")
