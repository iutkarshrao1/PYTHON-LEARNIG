# Take a string from the user
text = input("Enter a string: ")

# Initialize counters
vowels = 0
consonants = 0

# Check every character
for char in text.lower():

    # Check whether character is an alphabet
    if char.isalpha():

        # Check whether character is a vowel
        if char in "aeiou":
            vowels += 1
        else:
            consonants += 1

# Display results
print("Total vowels:", vowels)
print("Total consonants:", consonants)