# Q39: Write a program to read a file and write its contents into another file in reverse character order.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
source_path = os.path.join(base_dir, "sample.txt")
destination_path = os.path.join(base_dir, "demo_q39_reversed.txt")

with open(source_path, "r", encoding="utf-8") as source_file:
    contents = source_file.read()

reversed_contents = contents[::-1]

with open(destination_path, "w", encoding="utf-8") as destination_file:
    destination_file.write(reversed_contents)

print("Reversed character contents written to demo_q39_reversed.txt:")
with open(destination_path, "r", encoding="utf-8") as destination_file:
    print(destination_file.read())
