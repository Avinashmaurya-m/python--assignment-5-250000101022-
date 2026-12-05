# Assignment 5 - Question 36
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    words = file.read().split()
print("Longest word =", max(words, key=len) if words else "No words")
