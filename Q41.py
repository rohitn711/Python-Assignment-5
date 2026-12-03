# Q41: Write a program to check whether a specified file exists using standard file-related functions.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
existing_file = os.path.join(base_dir, "sample.txt")
missing_file = os.path.join(base_dir, "nonexistent_file.txt")

for path in (existing_file, missing_file):
    name = os.path.basename(path)
    print(f"Checking '{name}':")
    print(f"  os.path.exists() -> {os.path.exists(path)}")
    print(f"  os.path.isfile() -> {os.path.isfile(path)}")
    try:
        with open(path, "r", encoding="utf-8"):
            print("  open() check     -> File opened successfully.")
    except FileNotFoundError:
        print("  open() check     -> File does not exist (FileNotFoundError).")
