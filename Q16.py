# Assignment 5 - Question 16
# Run this file with Python 3.

with open("write_mode.txt", "w", encoding="utf-8") as file:
    file.write("Write mode replaces old content.")
with open("append_mode.txt", "a", encoding="utf-8") as file:
    file.write("This text is added at the end.\n")
print("Check write_mode.txt and append_mode.txt.")
