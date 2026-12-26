# Program to print hollow square pattern

rows = int(input("Enter number of rows: "))

# Outer loop controls rows
for i in range(rows):

    # Inner loop controls columns
    for j in range(rows):

        # Print stars at borders
        if i == 0 or i == rows - 1 or j == 0 or j == rows - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()