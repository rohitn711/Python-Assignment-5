# Q20: Write a program to store the first 100 natural numbers in a text file.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "demo_q20.txt")

with open(file_path, "w", encoding="utf-8") as file:
    for number in range(1, 101):
        file.write(f"{number}\n")

print("Stored numbers 1 to 100 in demo_q20.txt.")
with open(file_path, "r", encoding="utf-8") as file:
    numbers = file.read().splitlines()
print(f"Total lines written: {len(numbers)} (first={numbers[0]}, last={numbers[-1]})")
