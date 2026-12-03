# Q22: Write a program to demonstrate opening a file in write mode (w).

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q22.txt")

file = open(file_path, "w", encoding="utf-8")
print(f"File opened in mode: '{file.mode}'")
file.write("Demonstrating write mode ('w').\n")
file.write("Write mode creates a new file or overwrites an existing one.\n")
file.close()

with open(file_path, "r", encoding="utf-8") as read_file:
    print("Written contents:")
    print(read_file.read(), end="")
