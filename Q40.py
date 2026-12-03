# Q40: Write a program to merge the contents of two text files into a third file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_a_path = os.path.join(base_dir, "sample_a.txt")
file_b_path = os.path.join(base_dir, "sample_b.txt")
merged_path = os.path.join(base_dir, "demo_q40_merged.txt")

with open(file_a_path, "r", encoding="utf-8") as file_a:
    content_a = file_a.read()

with open(file_b_path, "r", encoding="utf-8") as file_b:
    content_b = file_b.read()

with open(merged_path, "w", encoding="utf-8") as merged_file:
    merged_file.write(content_a)
    if content_a and not content_a.endswith("\n"):
        merged_file.write("\n")
    merged_file.write(content_b)

print("Merged sample_a.txt and sample_b.txt into demo_q40_merged.txt:")
with open(merged_path, "r", encoding="utf-8") as merged_file:
    print(merged_file.read(), end="")
