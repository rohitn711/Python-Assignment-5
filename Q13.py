# Q13: Write a program to write multiple lines into a file using the writelines() function.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q13.txt")

lines_to_write = [
    "Line 1: Python makes file I/O concise.\n",
    "Line 2: writelines() writes a list of strings.\n",
    "Line 3: Remember to include newline characters.\n",
]

with open(file_path, "w", encoding="utf-8") as file:
    file.writelines(lines_to_write)

print("Multiple lines written to demo_q13.txt using writelines():")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
