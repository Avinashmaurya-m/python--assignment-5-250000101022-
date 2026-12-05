# Assignment 5 - Question 42
# Run this file with Python 3.

import os
filename = input("Enter filename: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Size:", os.path.getsize(filename), "bytes")
    print("Absolute path:", os.path.abspath(filename))
else:
    print("File does not exist.")
