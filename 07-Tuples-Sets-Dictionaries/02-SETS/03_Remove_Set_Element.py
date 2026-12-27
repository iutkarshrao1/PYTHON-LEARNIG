# Create a set
numbers = {10, 20, 30, 40, 50}

# Remove an element
numbers.remove(30)

# Display updated set
print("Updated set:", numbers)

# Discard does not raise an error if the element is absent
numbers.discard(100)
print("Set after discarding 100:", numbers)