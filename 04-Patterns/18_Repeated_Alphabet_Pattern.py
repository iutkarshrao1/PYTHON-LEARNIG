# Program to print repeated alphabet pattern

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):

    # Convert row number into alphabet
    ch = chr(64 + i)

    # Repeat the alphabet according to row number
    for j in range(i):
        print(ch, end=" ")

    print()