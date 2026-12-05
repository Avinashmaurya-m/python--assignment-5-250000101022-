# Assignment 5 - Question 31
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read().lower()
print("Vowels =", sum(ch in "aeiou" for ch in content))
