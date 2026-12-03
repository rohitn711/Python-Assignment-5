# Q24: Write a program to demonstrate opening a file in read and write mode (r+).

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q24.txt")

# Initialize the file because 'r+' requires an existing file.
with open(file_path, "w", encoding="utf-8") as init_file:
    init_file.write("Hello World!\nSecond line.\n")

with open(file_path, "r+", encoding="utf-8") as file:
    print(f"File opened in mode: '{file.mode}'")
    original_content = file.read()
    print("Original content read in r+ mode:")
    print(original_content, end="")

    file.seek(0)
    file.write("Hiya!")
    file.seek(0)
    updated_content = file.read()

print("\nUpdated content after writing in r+ mode:")
print(updated_content, end="")
