# Q21: Write a program to demonstrate opening a file in read mode (r).

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

file = open(file_path, "r", encoding="utf-8")
print(f"File opened in mode: '{file.mode}'")
print("File contents:")
print(file.read(), end="")
file.close()
