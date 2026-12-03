# Q48: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
sample_path = os.path.join(base_dir, "sample.txt")
missing_path = os.path.join(base_dir, "does_not_exist.txt")

if os.path.exists(sample_path):
    size_bytes = os.path.getsize(sample_path)
    print(f"'sample.txt' exists. Size: {size_bytes} bytes.")
else:
    print("'sample.txt' does not exist.")

if os.path.exists(missing_path):
    print(f"'does_not_exist.txt' exists. Size: {os.path.getsize(missing_path)} bytes.")
else:
    print("'does_not_exist.txt' does not exist, so getsize() is skipped.")
