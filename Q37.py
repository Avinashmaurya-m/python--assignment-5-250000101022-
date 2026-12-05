# Assignment 5 - Question 37
# Run this file with Python 3.

ch = input("Enter starting character: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith(ch):
            print(line, end="")
