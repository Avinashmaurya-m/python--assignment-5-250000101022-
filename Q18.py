# Assignment 5 - Question 18
# Run this file with Python 3.

name = input("Name: ")
roll = input("Roll number: ")
marks = input("Marks: ")
with open("student_details.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\nRoll Number: {roll}\nMarks: {marks}\n")
