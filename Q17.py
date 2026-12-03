# Q17: Write a program to copy the contents of one text file into another file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
source_path = os.path.join(base_dir, "sample.txt")
destination_path = os.path.join(base_dir, "demo_q17_copy.txt")

with open(source_path, "r", encoding="utf-8") as source_file:
    contents = source_file.read()

with open(destination_path, "w", encoding="utf-8") as destination_file:
    destination_file.write(contents)

print("Copied sample.txt to demo_q17_copy.txt successfully.")
with open(destination_path, "r", encoding="utf-8") as destination_file:
    print("Copied contents:")
    print(destination_file.read(), end="")
