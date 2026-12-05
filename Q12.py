# Assignment 5 - Question 12
# Run this file with Python 3.

names = ["Avi", "Rahul", "Priya", "Neha", "Aman"]
with open("students.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")
print("Names written.")
