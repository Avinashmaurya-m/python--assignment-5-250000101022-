# Assignment 5 - Question 43
# Run this file with Python 3.

import os
old = input("Current filename: ")
new = input("New filename: ")
if os.path.isfile(old):
    os.rename(old, new)
    print("Renamed successfully.")
else:
    print("File not found.")
