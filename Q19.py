# Q19: Write a program to store the multiplication table of a given number in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q19.txt")

number = int(input("Enter a number to generate its multiplication table: "))

with open(file_path, "w", encoding="utf-8") as file:
    file.write(f"Multiplication Table of {number}\n")
    file.write("-" * 28 + "\n")
    for i in range(1, 11):
        file.write(f"{number} x {i:2d} = {number * i}\n")

print(f"\nMultiplication table of {number} saved to demo_q19.txt:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read(), end="")
