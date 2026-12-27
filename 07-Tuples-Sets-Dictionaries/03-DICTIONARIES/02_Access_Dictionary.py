# Create a dictionary
student = {
    "name": "Utkarsh",
    "age": 19,
    "course": "BCA Hons AIML"
}

# Access values using keys
print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])

# get() safely returns None if a key is missing
print("City:", student.get("city", "Not available"))