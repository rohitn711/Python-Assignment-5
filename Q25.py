# Q25: Write a program to demonstrate opening a file in write and read mode (w+).

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q25.txt")

with open(file_path, "w+", encoding="utf-8") as file:
    print(f"File opened in mode: '{file.mode}'")
    file.write("Written using w+ mode.\n")
    file.write("Seeking back to 0 to read immediately.\n")
    file.seek(0)
    contents = file.read()

print("Contents read from the same w+ file handle:")
print(contents, end="")
