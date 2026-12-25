# Program to check vowel or consonant

ch = input("Enter an alphabet: ")

# Check whether input contains one alphabet
if len(ch) != 1 or not ch.isalpha():
    print("Please enter a single alphabet")

# Check whether the alphabet is a vowel
elif ch.lower() in "aeiou":
    print("Vowel")

else:
    print("Consonant")