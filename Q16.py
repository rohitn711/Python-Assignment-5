# Q16: Write a program to demonstrate the difference between write mode and append mode.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q16.txt")

# Step 1: Write mode ('w') creates or overwrites the file.
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Line 1: Written using 'w' mode.\n")

print("1. After initial write ('w'):")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")

# Step 2: Append mode ('a') adds new data to the end without erasing existing content.
with open(file_path, "a", encoding="utf-8") as file:
    file.write("Line 2: Appended using 'a' mode.\n")

print("\n2. After append ('a') - previous content is preserved:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")

# Step 3: Opening again in write mode ('w') erases previous content and writes fresh data.
with open(file_path, "w", encoding="utf-8") as file:
    file.write("New Line: Overwritten by opening again in 'w' mode.\n")

print("\n3. After second write ('w') - previous content was overwritten:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
