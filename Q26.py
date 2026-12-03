# Q26: Write a program to demonstrate opening a file in append and read mode (a+).

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q26.txt")

# Initialize demo_q26.txt cleanly so the demo is repeatable.
with open(file_path, "w", encoding="utf-8") as init_file:
    init_file.write("Existing line in file.\n")

with open(file_path, "a+", encoding="utf-8") as file:
    print(f"File opened in mode: '{file.mode}'")
    file.write("Appended line in a+ mode.\n")
    file.seek(0)
    contents = file.read()

print("Full contents read from the a+ file handle:")
print(contents, end="")
