# Q50: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q50.txt")

# 1. Create and write data into the file.
file = open(file_path, "w+", encoding="utf-8")
file.write("Step 1: File created and data written.\n")
file.write("Step 2: File read before closing and deleting.\n")

# 2. Move pointer to start and read its contents.
file.seek(0)
print("Contents of demo_q50.txt:")
print(file.read(), end="")

# 3. Close the file and verify it is closed.
file.close()
print(f"File closed? {file.closed}")

# 4. Delete the file.
if os.path.exists(file_path):
    os.remove(file_path)
    print(f"Deleted demo_q50.txt. Exists now? {os.path.exists(file_path)}")
