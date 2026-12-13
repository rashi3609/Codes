# Python Dictionary

student = {
    "name": "Ravi",
    "age": 18,
    "course": "Python"
}

print("Dictionary:", student)

# Access value
print("Name:", student["name"])

# Add element
student["marks"] = 90
print("After adding:", student)

# Update value
student["age"] = 19
print("After updating:", student)

# Remove element
student.pop("course")
print("After removing:", student)

# Display keys and values
print("Keys:", student.keys())
print("Values:", student.values())
