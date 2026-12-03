# Q15: Write a program to append additional text to an existing file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q15.txt")

# Initialize demo_q15.txt so the script is self-contained and repeatable.
if not os.path.exists(file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("Initial line in the file.\n")

with open(file_path, "a", encoding="utf-8") as file:
    file.write("Appended line: Python makes appending easy.\n")

print("Contents of demo_q15.txt after appending:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
