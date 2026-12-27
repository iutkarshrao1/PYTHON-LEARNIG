# Take the main string
text = input("Enter main string: ")

# Take the substring
sub = input("Enter substring to check: ")

# Check whether substring exists
if sub in text:
    print("Substring exists.")
else:
    print("Substring does not exist.")