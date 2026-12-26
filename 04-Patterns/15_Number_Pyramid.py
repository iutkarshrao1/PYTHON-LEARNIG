# Program to print number pyramid

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Print leading spaces
    for j in range(rows - i):
        print(" ", end=" ")

    # Print increasing numbers
    for j in range(1, i + 1):
        print(j, end=" ")

    # Print decreasing numbers
    for j in range(i - 1, 0, -1):
        print(j, end=" ")

    print()
    