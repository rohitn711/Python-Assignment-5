# Q08: Write a program to count the total number of words in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

words = contents.split()
total_words = len(words)
print(f"Total number of words in sample.txt: {total_words}")
