# Take a string from the user
text = input("Enter a string: ")

# Initialize digit counter
count = 0

# Check every character
for char in text:

    # Check whether character is a digit
    if char.isdigit():
        count += 1

# Display total digits
print("Total digits:", count)