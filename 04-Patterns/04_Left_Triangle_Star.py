# Program to print left-aligned triangle pattern

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Print spaces before stars
    for j in range(rows - i):
        print(" ", end=" ")

    # Print stars
    for j in range(i):
        print("*", end=" ")

    print()