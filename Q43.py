# Q43: Write a program to rename an existing file using the os module.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
old_path = os.path.join(base_dir, "demo_q43_old.txt")
new_path = os.path.join(base_dir, "demo_q43_new.txt")

# Create/reset demo files so renaming is safe and repeatable.
with open(old_path, "w", encoding="utf-8") as file:
    file.write("This file will be renamed using os.rename().\n")

if os.path.exists(new_path):
    os.remove(new_path)

os.rename(old_path, new_path)

print(f"Renamed 'demo_q43_old.txt' to 'demo_q43_new.txt'.")
print(f"Does demo_q43_old.txt exist? {os.path.exists(old_path)}")
print(f"Does demo_q43_new.txt exist? {os.path.exists(new_path)}")
