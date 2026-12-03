# Python Assignment 5: File Handling & OS Module

A collection of 50 beginner-friendly Python 3 programs covering text file reading, writing, appending, file opening modes, file pointer operations (`tell()` and `seek()`), character/word/line analysis, file transformations, and filesystem management using the `os` and `os.path` modules.

## Overview

- **Total Number of Questions:** 50
- **Python Version:** Python 3.13+ (Python 3)
- **Topics Covered:**
  - Opening and closing files (`open()`, `close()`, `.closed`, `with` context manager)
  - Reading methods (`read()`, `read(n)`, `readline()`, `readlines()`)
  - Writing and appending (`write()`, `writelines()`)
  - File access modes (`r`, `w`, `a`, `r+`, `w+`, `a+`)
  - File pointer navigation (`tell()`, `seek()`)
  - Text analytics (character, line, word, vowel, case, digit, and special character counts; word search; longest word)
  - File transformations (copying, uppercase conversion, character reversal, merging two files)
  - OS & path utilities (`os.rename()`, `os.remove()`, `os.mkdir()`, `os.listdir()`, `os.path.exists()`, `os.path.isfile()`, `os.path.isdir()`, `os.path.getsize()`)

## Repository Structure

```text
Python-Assignment-5/
├── .gitignore
├── README.md
├── sample.txt
├── sample_a.txt
├── sample_b.txt
├── sample_dir/
│   ├── data.txt
│   └── notes.txt
├── Q01.py
├── Q02.py
├── ...
└── Q50.py
```

- `sample.txt`, `sample_a.txt`, `sample_b.txt`, and `sample_dir/` are read-only sample assets used by inspection/read questions.
- Scripts that demonstrate write, append, copy, merge, rename, directory creation, or delete operations create isolated `demo_*` files/directories (ignored by `.gitignore`) so sample files remain untouched and every script is safe and repeatable.

## How to Run

1. Navigate to the `Python-Assignment-5` directory:
   ```bash
   cd Python-Assignment-5
   ```
2. Run any program using Python 3:
   ```bash
   python Q01.py
   ```
   (Each script anchors its paths to its own directory, so it also works when invoked from outside the folder, e.g. `python Python-Assignment-5/Q01.py`.)

## Question Index

| No. | Question | File |
| --- | --- | --- |
| 01 | Open an existing text file in read mode and display its contents. | [Q01.py](Q01.py) |
| 02 | Read the entire contents of a file using the `read()` function. | [Q02.py](Q02.py) |
| 03 | Read only the first 10 characters from a file. | [Q03.py](Q03.py) |
| 04 | Read a file line by line using the `readline()` function. | [Q04.py](Q04.py) |
| 05 | Read all lines of a file using the `readlines()` function. | [Q05.py](Q05.py) |
| 06 | Count the total number of characters in a text file. | [Q06.py](Q06.py) |
| 07 | Count the total number of lines in a text file. | [Q07.py](Q07.py) |
| 08 | Count the total number of words in a text file. | [Q08.py](Q08.py) |
| 09 | Display only those lines of a file that contain a particular word. | [Q09.py](Q09.py) |
| 10 | Display the contents of a file in reverse order of lines. | [Q10.py](Q10.py) |
| 11 | Create a new text file and write a welcome message into it. | [Q11.py](Q11.py) |
| 12 | Write five student names into a text file. | [Q12.py](Q12.py) |
| 13 | Write multiple lines into a file using the `writelines()` function. | [Q13.py](Q13.py) |
| 14 | Accept text from the user and store it in a file. | [Q14.py](Q14.py) |
| 15 | Append additional text to an existing file. | [Q15.py](Q15.py) |
| 16 | Demonstrate the difference between write mode and append mode. | [Q16.py](Q16.py) |
| 17 | Copy the contents of one text file into another file. | [Q17.py](Q17.py) |
| 18 | Write student details such as name, roll number and marks into a file. | [Q18.py](Q18.py) |
| 19 | Store the multiplication table of a given number in a text file. | [Q19.py](Q19.py) |
| 20 | Store the first 100 natural numbers in a text file. | [Q20.py](Q20.py) |
| 21 | Demonstrate opening a file in read mode (`r`). | [Q21.py](Q21.py) |
| 22 | Demonstrate opening a file in write mode (`w`). | [Q22.py](Q22.py) |
| 23 | Demonstrate opening a file in append mode (`a`). | [Q23.py](Q23.py) |
| 24 | Demonstrate opening a file in read and write mode (`r+`). | [Q24.py](Q24.py) |
| 25 | Demonstrate opening a file in write and read mode (`w+`). | [Q25.py](Q25.py) |
| 26 | Demonstrate opening a file in append and read mode (`a+`). | [Q26.py](Q26.py) |
| 27 | Display the current file pointer position using `tell()`. | [Q27.py](Q27.py) |
| 28 | Change the file pointer position using `seek()`. | [Q28.py](Q28.py) |
| 29 | Read a file from a specified file pointer position. | [Q29.py](Q29.py) |
| 30 | Demonstrate the use of `close()` and check whether a file is closed. | [Q30.py](Q30.py) |
| 31 | Count the number of vowels in a text file. | [Q31.py](Q31.py) |
| 32 | Count the number of uppercase and lowercase letters in a file. | [Q32.py](Q32.py) |
| 33 | Count the number of digits and special characters in a text file. | [Q33.py](Q33.py) |
| 34 | Count the occurrences of a particular word in a text file. | [Q34.py](Q34.py) |
| 35 | Search for a specific word in a file and display whether it exists. | [Q35.py](Q35.py) |
| 36 | Find the longest word in a text file. | [Q36.py](Q36.py) |
| 37 | Read a file and display only those lines that start with a particular character. | [Q37.py](Q37.py) |
| 38 | Read a text file and convert all lowercase letters into uppercase letters in another file. | [Q38.py](Q38.py) |
| 39 | Read a file and write its contents into another file in reverse character order. | [Q39.py](Q39.py) |
| 40 | Merge the contents of two text files into a third file. | [Q40.py](Q40.py) |
| 41 | Check whether a specified file exists using standard file-related functions. | [Q41.py](Q41.py) |
| 42 | Display the name and other available information of a file using appropriate file-related functions. | [Q42.py](Q42.py) |
| 43 | Rename an existing file using the `os` module. | [Q43.py](Q43.py) |
| 44 | Delete an existing file using the `os` module. | [Q44.py](Q44.py) |
| 45 | Create a new directory using the `os` module. | [Q45.py](Q45.py) |
| 46 | Display all filenames present in a specified directory. | [Q46.py](Q46.py) |
| 47 | Check whether a specified path represents a file or directory. | [Q47.py](Q47.py) |
| 48 | Demonstrate the use of `os.path.exists()` and `os.path.getsize()`. | [Q48.py](Q48.py) |
| 49 | Rename a text file and then display its contents. | [Q49.py](Q49.py) |
| 50 | Create a text file, write data into it, read its contents, close it and finally delete it. | [Q50.py](Q50.py) |
