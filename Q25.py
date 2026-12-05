# Assignment 5 - Question 25
# Run this file with Python 3.

with open("write_read.txt", "w+", encoding="utf-8") as file:
    file.write("Hello from w+ mode.")
    file.seek(0)
    print(file.read())
