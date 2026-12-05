# Assignment 5 - Question 45
# Run this file with Python 3.

import os
directory = input("New directory name: ")
os.makedirs(directory, exist_ok=True)
print("Directory created:", directory)
