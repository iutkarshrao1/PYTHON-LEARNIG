# Take two strings from the user
first = input("Enter first string: ")
second = input("Enter second string: ")

# Compare both strings
if first == second:
    print("Both strings are equal.")
else:
    print("Both strings are different.")

# Compare without considering uppercase/lowercase
if first.lower() == second.lower():
    print("Both strings are equal ignoring case.")