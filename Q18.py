# Q18: Write a program to write student details such as name, roll number and marks into a file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q18.txt")

name = input("Enter student name: ").strip()
roll_number = input("Enter roll number: ").strip()
marks = input("Enter marks: ").strip()

with open(file_path, "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Roll Number: {roll_number}\n")
    file.write(f"Marks: {marks}\n")

print("\nStudent details saved to demo_q18.txt:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
