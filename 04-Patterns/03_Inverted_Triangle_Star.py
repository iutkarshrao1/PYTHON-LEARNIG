# Program to print inverted triangle

rows = int(input("Enter number of rows: "))

# Start from maximum rows and decrease
for i in range(rows, 0, -1):

    # Print stars in each row
    for j in range(i):
        print("*", end=" ")

    print()