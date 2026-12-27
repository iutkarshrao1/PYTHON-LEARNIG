# Global variable
number = 100

def display():

    # Local variable
    value = 50

    print("Local variable:", value)
    print("Global variable:", number)

# Call function
display()

# Display global variable outside function
print("Outside function:", number)