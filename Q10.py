# Assignment 5 - Question 10
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
for line in reversed(lines):
    print(line, end="")
