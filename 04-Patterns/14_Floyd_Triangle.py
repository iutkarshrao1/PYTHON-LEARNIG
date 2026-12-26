# Program to print Floyd's triangle

rows = int(input("Enter number of rows: "))

# Start counting from 1
num = 1

for i in range(1, rows + 1):

    # Print numbers in each row
    for j in range(i):
        print(num, end=" ")

        # Increase number after printing
        num += 1

    print()