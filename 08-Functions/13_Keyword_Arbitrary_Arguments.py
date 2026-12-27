# Define function using **kwargs
def student_details(**details):

    # Display each key and value
    for key, value in details.items():
        print(key, ":", value)

# Call function
student_details(
    name="Utkarsh",
    age=19,
    course="BCA Hons AIML"
)