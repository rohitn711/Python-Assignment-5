# Q09: Write a program to display only those lines of a file that contain a particular word.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

search_word = input("Enter the word to search for: ").strip()

if not search_word:
    print("No word entered.")
else:
    found = False
    print(f"\nLines containing '{search_word}':")
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if search_word.lower() in line.lower():
                print(f"Line {line_number}: {line.rstrip()}")
                found = True

    if not found:
        print(f"No lines contained the word '{search_word}'.")
