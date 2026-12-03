# Q04: Write a program to read a file line by line using the readline() function.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

print("Reading file line by line using readline():")
with open(file_path, "r", encoding="utf-8") as file:
    line_number = 1
    line = file.readline()
    while line != "":
        print(f"Line {line_number}: {line.rstrip()}")
        line_number += 1
        line = file.readline()
