# Program to print zero-one triangle

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    for j in range(1, i + 1):

        # Print 1 when row and column sum is even
        if (i + j) % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")

    print()