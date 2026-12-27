# Take a sentence from the user
text = input("Enter a sentence: ")

# Ask which word to replace
old_word = input("Enter word to replace: ")

# Ask for the new word
new_word = input("Enter new word: ")

# Replace the old word
result = text.replace(old_word, new_word)

# Display updated sentence
print("Updated sentence:", result)