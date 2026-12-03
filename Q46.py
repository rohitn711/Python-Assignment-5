# Q46: Write a program to display all filenames present in a specified directory.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
target_dir = os.path.join(base_dir, "sample_dir")

entries = os.listdir(target_dir)
filenames = [entry for entry in entries if os.path.isfile(os.path.join(target_dir, entry))]

print("Filenames in 'sample_dir':")
for filename in sorted(filenames):
    print(f"- {filename}")
