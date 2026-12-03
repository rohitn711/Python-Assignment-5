# Q47: Write a program to check whether a specified path represents a file or directory.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
paths_to_check = [
    os.path.join(base_dir, "sample.txt"),
    os.path.join(base_dir, "sample_dir"),
    os.path.join(base_dir, "unknown_path"),
]

for path in paths_to_check:
    name = os.path.basename(path)
    if os.path.isfile(path):
        print(f"'{name}' is a FILE.")
    elif os.path.isdir(path):
        print(f"'{name}' is a DIRECTORY.")
    else:
        print(f"'{name}' does NOT exist.")
