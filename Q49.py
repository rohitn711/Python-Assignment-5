# Q49: Write a program to rename a text file and then display its contents.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
old_path = os.path.join(base_dir, "demo_q49_old.txt")
new_path = os.path.join(base_dir, "demo_q49_new.txt")

# Initialize source file and remove any previous target so os.rename() is repeatable.
with open(old_path, "w", encoding="utf-8") as file:
    file.write("Hello from the original file!\n")
    file.write("This content is displayed after renaming.\n")

if os.path.exists(new_path):
    os.remove(new_path)

os.rename(old_path, new_path)
print("Renamed 'demo_q49_old.txt' to 'demo_q49_new.txt'.")

with open(new_path, "r", encoding="utf-8") as file:
    print("Contents of 'demo_q49_new.txt':")
    print(file.read(), end="")
