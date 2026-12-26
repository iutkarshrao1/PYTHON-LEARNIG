# Program to print alphabet triangle

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Start alphabet from A in every row
    for j in range(i):

        # Convert number into alphabet
        ch = chr(65 + j)

        print(ch, end=" ")

    print()