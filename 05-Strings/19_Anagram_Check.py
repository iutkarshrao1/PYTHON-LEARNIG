# Take two words from the user
first = input("Enter first word: ")
second = input("Enter second word: ")

# Convert to lowercase and remove spaces
first = first.replace(" ", "").lower()
second = second.replace(" ", "").lower()

# Sort the characters of both words
word1 = sorted(first)
word2 = sorted(second)

# Compare sorted characters
if word1 == word2:
    print("Both words are anagrams.")
else:
    print("Both words are not anagrams.")