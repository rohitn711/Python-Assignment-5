# Q35: Write a program to search for a specific word in a file and display whether it exists.

import os
import string

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

search_word = input("Enter the word to search for: ").strip()

if not search_word:
    print("No word entered.")
else:
    with open(file_path, "r", encoding="utf-8") as file:
        contents = file.read()

    words = [word.strip(string.punctuation).lower() for word in contents.split()]
    if search_word.lower() in words:
        print(f"Yes, the word '{search_word}' exists in sample.txt.")
    else:
        print(f"No, the word '{search_word}' does not exist in sample.txt.")
