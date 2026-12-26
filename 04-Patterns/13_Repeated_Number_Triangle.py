# Program to print repeated number triangle

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Print the current row number repeatedly
    for j in range(i):
        print(i, end=" ")

    print()