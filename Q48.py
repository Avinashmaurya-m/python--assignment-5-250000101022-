# Assignment 5 - Question 48
# Run this file with Python 3.

import os
path = input("Enter path: ")
print("Exists:", os.path.exists(path))
if os.path.exists(path) and os.path.isfile(path):
    print("Size:", os.path.getsize(path), "bytes")
