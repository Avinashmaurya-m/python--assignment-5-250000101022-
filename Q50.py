# Assignment 5 - Question 50
# Run this file with Python 3.

import os
filename = "temporary_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("This is sample data.")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
os.remove(filename)
print("File closed automatically and deleted.")
