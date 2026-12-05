# Assignment 5 - Question 8
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
print("Words =", len(content.split()))
