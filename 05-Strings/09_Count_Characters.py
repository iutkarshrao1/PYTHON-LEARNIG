# Take a string from the user
text = input("Enter a string: ")

# Initialize counter
count = 0

# Check each character
for char in text:

    # Count only non-space characters
    if not char.isspace():
        count += 1

# Display result
print("Total characters without spaces:", count)