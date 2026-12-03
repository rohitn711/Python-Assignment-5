# Q36: Write a program to find the longest word in a text file.

import os
import string

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read()

cleaned_words = [word.strip(string.punctuation) for word in contents.split()]
cleaned_words = [word for word in cleaned_words if word]

if cleaned_words:
    longest_word = max(cleaned_words, key=len)
    print(f"Longest word: '{longest_word}' (length: {len(longest_word)})")
else:
    print("The file contains no words.")
