# Assignment 5 - Question 24
# Run this file with Python 3.

with open("sample.txt", "r+", encoding="utf-8") as file:
    content = file.read()
    file.seek(0)
    file.write("Updated: " + content)
