# Assignment 5 - Question 44
# Run this file with Python 3.

import os
filename = input("Filename to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("Deleted.")
else:
    print("File not found.")
