# Take a sentence from the user
text = input("Enter a sentence: ")

# Take the word to search
word = input("Enter word to find: ")

# Check whether word exists
if word in text:
    print("Word found in the sentence.")
else:
    print("Word not found.")