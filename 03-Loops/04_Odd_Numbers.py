# Program to print odd numbers from 1 to 50

for i in range(1, 51):

    # Odd numbers leave remainder 1 when divided by 2
    if i % 2 != 0:
        print(i)