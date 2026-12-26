# Program to print hollow triangle pattern

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    for j in range(1, i + 1):

        # Print stars at the triangle borders
        if j == 1 or j == i or i == rows:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()