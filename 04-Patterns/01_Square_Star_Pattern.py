# Program to print a square star pattern

# Accept number of rows
rows = int(input("Enter number of rows: "))

# Outer loop controls rows
for i in range(rows):

    # Inner loop prints stars in each row
    for j in range(rows):
        print("*", end=" ")

    # Move to next line
    print()