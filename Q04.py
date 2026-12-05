# Assignment 5 - Question 4
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
