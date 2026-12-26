# Program to print butterfly star pattern

rows = int(input("Enter number of rows: "))

# Upper half of butterfly
for i in range(1, rows + 1):

    # Print left stars
    for j in range(i):
        print("*", end=" ")

    # Print middle spaces
    for j in range(2 * (rows - i)):
        print(" ", end=" ")

    # Print right stars
    for j in range(i):
        print("*", end=" ")

    print()

# Lower half of butterfly
for i in range(rows - 1, 0, -1):

    # Print left stars
    for j in range(i):
        print("*", end=" ")

    # Print middle spaces
    for j in range(2 * (rows - i)):
        print(" ", end=" ")

    # Print right stars
    for j in range(i):
        print("*", end=" ")

    print()