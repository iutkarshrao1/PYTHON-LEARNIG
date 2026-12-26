# Program to print diamond star pattern

rows = int(input("Enter number of rows: "))

# Upper half of diamond
for i in range(1, rows + 1):

    # Print spaces
    for j in range(rows - i):
        print(" ", end="")

    # Print stars
    for j in range(2 * i - 1):
        print("*", end="")

    print()

# Lower half of diamond
for i in range(rows - 1, 0, -1):

    # Print spaces
    for j in range(rows - i):
        print(" ", end="")

    # Print stars
    for j in range(2 * i - 1):
        print("*", end="")

    print()