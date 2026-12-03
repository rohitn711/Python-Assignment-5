# Q29: Write a program to read a file from a specified file pointer position.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

position = int(input("Enter the starting file pointer position (non-negative integer): "))

if position < 0:
    print("Position must be non-negative.")
else:
    with open(file_path, "r", encoding="utf-8") as file:
        file.seek(position)
        print(f"\nReading from pointer position {file.tell()}:")
        print(file.read(), end="")
