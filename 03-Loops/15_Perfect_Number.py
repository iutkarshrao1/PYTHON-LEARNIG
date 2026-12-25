# Program to check perfect number

num = int(input("Enter a number: "))

# Initialize sum of factors
total = 0

# Check positive numbers
if num > 1:

    # Find proper divisors
    for i in range(1, num):
        if num % i == 0:
            total = total + i

    # Compare sum with original number
    if total == num:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

else:
    print("Not a Perfect Number")