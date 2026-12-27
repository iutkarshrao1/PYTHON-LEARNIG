# Import string module
import string

# Take a sentence from the user
text = input("Enter a sentence: ")

# Create an empty result string
result = ""

# Check every character
for char in text:

    # Add character if it is not punctuation
    if char not in string.punctuation:
        result += char

# Display result
print("Without punctuation:", result)