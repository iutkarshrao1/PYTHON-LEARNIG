# Program to print inverted pyramid

rows = int(input("Enter number of rows: "))

for i in range(rows, 0, -1):

    # Print leading spaces
    for j in range(rows - i):
        print(" ", end="")

    # Print decreasing odd number of stars
    for j in range(2 * i - 1):
        print("*", end="")

    print()