# Create a dictionary
student = {
    "name": "Utkarsh",
    "age": 19,
    "course": "BCA Hons AIML"
}

# Delete age key
del student["age"]

# Display updated dictionary
print("Updated student:", student)

# Remove course using pop()
student.pop("course")

print("Final dictionary:", student)