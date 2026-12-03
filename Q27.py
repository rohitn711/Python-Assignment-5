# Q27: Write a program to display the current file pointer position using tell().

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    print(f"Initial pointer position: {file.tell()}")
    chunk = file.read(10)
    print(f"Read 10 characters ({chunk!r}) -> pointer position: {file.tell()}")
    rest_of_line = file.readline()
    print(f"Read rest of first line ({rest_of_line!r}) -> pointer position: {file.tell()}")
