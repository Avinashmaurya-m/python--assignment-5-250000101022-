# Assignment 5 - Question 20
# Run this file with Python 3.

with open("numbers.txt", "w", encoding="utf-8") as file:
    for n in range(1, 101):
        file.write(str(n) + "\n")
