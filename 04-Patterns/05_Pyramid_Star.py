# Program to print pyramid star pattern

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Print leading spaces
    for j in range(rows - i):
        print(" ", end="")

    # Print stars with spaces between them
    for j in range(2 * i - 1):
        print("*", end="")

    print()