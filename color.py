# Create an empty dictionary to store person's information
person = {}

# Get user input for each field
print("Please enter the following information:")
person['name'] = input("Name: ")
person['age'] = input("Age: ")
person['favorite_color'] = input("Favorite color: ")

# You could add additional fields as needed
# person['city'] = input("City: ")

# Display the collected information
print("\nPerson's Information:")
for key, value in person.items():
    print(f"{key.title()}: {value}")

# Alternative display option:
# print("\nPerson's Information (raw dictionary):")
# print(person)