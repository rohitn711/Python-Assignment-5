# Q23: Write a program to demonstrate opening a file in append mode (a).

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q23.txt")

# Ensure demo_q23.txt starts cleanly with initial content.
with open(file_path, "w", encoding="utf-8") as init_file:
    init_file.write("Original line 1.\n")

file = open(file_path, "a", encoding="utf-8")
print(f"File opened in mode: '{file.mode}'")
file.write("Appended line 2 using 'a' mode.\n")
file.close()

with open(file_path, "r", encoding="utf-8") as read_file:
    print("Contents after appending:")
    print(read_file.read(), end="")
