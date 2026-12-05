# Assignment 5 - Question 28
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(5)
    print("After position 5:", file.tell())
    print(file.read())
