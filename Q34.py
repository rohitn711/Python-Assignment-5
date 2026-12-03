# Q34: Write a program to count the occurrences of a particular word in a text file.

import os
import string

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

target_word = input("Enter the word to count: ").strip()

if not target_word:
    print("No word entered.")
else:
    with open(file_path, "r", encoding="utf-8") as file:
        contents = file.read()

    words = [word.strip(string.punctuation).lower() for word in contents.split()]
    count = words.count(target_word.lower())
    print(f"The word '{target_word}' occurs {count} time(s) in sample.txt.")
