# Assignment 5 - Question 15
# Run this file with Python 3.

text = input("Enter text to append: ")
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write("\n" + text)
print("Appended.")
