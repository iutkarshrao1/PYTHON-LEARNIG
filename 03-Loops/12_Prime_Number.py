# Program to check whether a number is prime

num = int(input("Enter a number: "))

# Prime numbers are greater than 1
if num <= 1:
    print("Not a Prime Number")

else:
    # Assume number is prime
    is_prime = True

    # Check divisibility from 2 to num-1
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    # Display result
    if is_prime:
        print("Prime Number")
    else:
        print("Not a Prime Number")