# Program to print a star triangle pattern

# Accept number of rows
rows = int(input("Enter number of rows: "))

# Outer loop controls rows
for i in range(1, rows + 1):

    # Inner loop prints stars
    for j in range(i):
        print("*", end=" ")

    # Move to next line
    print()