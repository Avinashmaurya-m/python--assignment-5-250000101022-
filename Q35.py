# Assignment 5 - Question 35
# Run this file with Python 3.

word = input("Enter word to search: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    found = word in file.read()
print("Word exists." if found else "Word not found.")
