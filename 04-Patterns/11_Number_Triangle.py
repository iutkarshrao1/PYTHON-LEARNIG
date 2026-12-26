# Program to print number triangle

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Print numbers from 1 to current row
    for j in range(1, i + 1):
        print(j, end=" ")

    print()
    