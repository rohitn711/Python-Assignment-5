# Q45: Write a program to create a new directory using the os module.

import os

base_dir = os.path.dirname(os.path.abspath(__file__))
new_dir_path = os.path.join(base_dir, "demo_q45_dir")

if not os.path.exists(new_dir_path):
    os.mkdir(new_dir_path)
    print("Created new directory: demo_q45_dir")
else:
    print("Directory 'demo_q45_dir' already exists.")

print(f"Is 'demo_q45_dir' a directory? {os.path.isdir(new_dir_path)}")
