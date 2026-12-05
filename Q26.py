# Assignment 5 - Question 26
# Run this file with Python 3.

with open("append_read.txt", "a+", encoding="utf-8") as file:
    file.write("New appended line.\n")
    file.seek(0)
    print(file.read())
