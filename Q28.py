# Q28: Write a program to change the file pointer position using seek().

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

with open(file_path, "r", encoding="utf-8") as file:
    print("First 6 characters from start:", repr(file.read(6)))
    print("Current pointer position:", file.tell())

    file.seek(0)
    print("After seek(0), pointer position:", file.tell())
    print("First line:", file.readline().rstrip())

    file.seek(7)
    print("After seek(7), pointer position:", file.tell())
    print("Next 11 characters from position 7:", repr(file.read(11)))
