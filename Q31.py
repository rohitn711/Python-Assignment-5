# Q31: Write a program to count the number of vowels in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

vowels = "aeiouAEIOU"
vowel_count = 0

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

for ch in contents:
    if ch in vowels:
        vowel_count += 1

print(f"Total number of vowels in sample.txt: {vowel_count}")
