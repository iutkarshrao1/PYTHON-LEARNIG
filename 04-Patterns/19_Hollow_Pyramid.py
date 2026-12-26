# Program to print hollow pyramid

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Print leading spaces
    for j in range(rows - i):
        print(" ", end="")

    # Print pyramid outline
    for j in range(1, 2 * i):

        # Print stars at the left and right borders
        if j == 1 or j == 2 * i - 1 or i == rows:
            print("*", end="")
        else:
            print(" ", end="")

    print()