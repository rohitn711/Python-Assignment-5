# Q12: Write a program to write five student names into a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q12.txt")

student_names = ["Aarav", "Diya", "Kabir", "Meera", "Rohan"]

with open(file_path, "w", encoding="utf-8") as file:
    for name in student_names:
        file.write(name + "\n")

print("Wrote five student names to demo_q12.txt:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
