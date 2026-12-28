# Using regular expressions
import re

text = "Python is easy. Python is powerful."

# Searching for a word
result = re.search("Python", text)

if result:
    print("Word found")
else:
    print("Word not found")

# Finding all occurrences
matches = re.findall("Python", text)

print("Total matches:", len(matches))