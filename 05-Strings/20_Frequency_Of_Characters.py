# Take a string from the user
text = input("Enter a string: ")

# Create an empty dictionary
frequency = {}

# Count each character
for char in text:

    # Check whether character already exists
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

# Display character frequencies
print("Character frequency:")

for char, count in frequency.items():
    print(char, ":", count)