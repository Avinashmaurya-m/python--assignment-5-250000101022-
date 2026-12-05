# Assignment 5 - Question 34
# Run this file with Python 3.

word = input("Enter word: ")
with open("sample.txt", "r", encoding="utf-8") as file:
    words = file.read().split()
print("Occurrences =", sum(w.strip(".,!?;:").casefold() == word.casefold() for w in words))
