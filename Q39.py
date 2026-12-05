# Assignment 5 - Question 39
# Run this file with Python 3.

with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
with open("reverse_chars.txt", "w", encoding="utf-8") as file:
    file.write(content[::-1])
