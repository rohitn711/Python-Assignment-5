# Q44: Write a program to delete an existing file using the os module.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q44.txt")

# Create the demo file first so deletion is always safe and repeatable.
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Temporary file created to demonstrate os.remove().\n")

print(f"Created demo_q44.txt. Exists? {os.path.exists(file_path)}")

os.remove(file_path)
print("Deleted demo_q44.txt using os.remove().")
print(f"Exists after deletion? {os.path.exists(file_path)}")
