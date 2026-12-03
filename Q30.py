# Q30: Write a program to demonstrate the use of close() and check whether a file is closed.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

file = open(file_path, "r", encoding="utf-8")
print(f"File name: {os.path.basename(file.name)}")
print(f"Is file closed before close()? {file.closed}")

first_line = file.readline().rstrip()
print(f"First line read: {first_line}")

file.close()
print(f"Is file closed after close()? {file.closed}")
