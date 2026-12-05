# Assignment 5 - Question 14
# Run this file with Python 3.

text = input("Enter text to save: ")
with open("user_text.txt", "w", encoding="utf-8") as file:
    file.write(text)
print("Saved.")
