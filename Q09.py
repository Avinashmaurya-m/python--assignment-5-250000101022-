# Assignment 5 - Question 9
# Run this file with Python 3.

word = input("Enter word to search: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        if word in line:
            print(line, end="")
