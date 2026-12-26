# Program to print right triangle star pattern

rows = int(input("Enter number of rows: "))

# Outer loop controls rows
for i in range(1, rows + 1):

    # Print stars equal to row number
    for j in range(i):
        print("*", end=" ")

    print()