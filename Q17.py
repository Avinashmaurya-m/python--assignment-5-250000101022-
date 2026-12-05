# Assignment 5 - Question 17
# Run this file with Python 3.

with open("source.txt", "r", encoding="utf-8") as source:
    content = source.read()
with open("copy.txt", "w", encoding="utf-8") as destination:
    destination.write(content)
print("File copied.")
