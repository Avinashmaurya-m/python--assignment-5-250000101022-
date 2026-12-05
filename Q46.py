# Assignment 5 - Question 46
# Run this file with Python 3.

import os
directory = input("Directory path (blank for current): ") or "."
if os.path.isdir(directory):
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory not found.")
