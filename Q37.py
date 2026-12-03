# Q37: Write a program to read a file and display only those lines that start with a particular character.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

start_char = input("Enter the starting character: ").strip()

if not start_char:
    print("No character entered.")
else:
    target = start_char[0]
    found = False
    print(f"\nLines starting with '{target}':")
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if line.startswith(target):
                print(f"Line {line_number}: {line.rstrip()}")
                found = True

    if not found:
        print(f"No lines start with '{target}'.")
