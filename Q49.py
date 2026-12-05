# Assignment 5 - Question 49
# Run this file with Python 3.

import os
old = input("Current filename: ")
new = input("New filename: ")
if os.path.isfile(old):
    os.rename(old, new)
    with open(new, "r", encoding="utf-8") as file:
        print(file.read())
else:
    print("File not found.")
