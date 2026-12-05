# Assignment 5 - Question 38
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as source:
    content = source.read()
with open("uppercase.txt", "w", encoding="utf-8") as destination:
    destination.write(content.upper())
print("Converted content saved to uppercase.txt")
