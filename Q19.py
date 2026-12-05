# Assignment 5 - Question 19
# Run this file with Python 3.

n = int(input("Enter number: "))
with open("table.txt", "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{n} x {i} = {n*i}\n")
