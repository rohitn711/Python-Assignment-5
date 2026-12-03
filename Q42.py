# Q42: Write a program to display the name and other available information of a file using appropriate file-related functions.

import os
from datetime import datetime

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "sample.txt")

file = open(file_path, "r", encoding="utf-8")
stats = os.stat(file_path)

print("File Object Attributes:")
print(f"  File name (file.name)     : {os.path.basename(file.name)}")
print(f"  Full path                 : {os.path.abspath(file.name)}")
print(f"  Mode (file.mode)          : {file.mode}")
print(f"  Encoding (file.encoding)  : {file.encoding}")
print(f"  Closed? (file.closed)     : {file.closed}")
print(f"  Readable? (readable())    : {file.readable()}")
print(f"  Writable? (writable())    : {file.writable()}")

print("\nFile System Information:")
print(f"  Size (os.path.getsize())  : {os.path.getsize(file_path)} bytes")
print(f"  Last modified             : {datetime.fromtimestamp(stats.st_mtime)}")

file.close()
print(f"  Closed after close()      : {file.closed}")
