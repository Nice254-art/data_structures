# =============================================
# Creating Dictionaries in Python
# =============================================

# 1. Empty Dictionary
empty_dict = {}
print("Empty Dictionary:", empty_dict)

# 2. Dictionary with key-value pairs
student = {
    "name": "John Doe",
    "age": 21,
    "major": "Computer Science",
    "gpa": 3.8,
    "courses": ["Data Structures", "Algorithms", "Database Systems"]
}
print("\nStudent Dictionary:")
print(student)

# 3. Using dict() constructor
another_student = dict(name="Jane Smith", age=22, major="Mathematics")
print("\nAnother Student (using dict()):")
print(another_student)

# 4. From list of tuples
country_codes = dict([("US", "United States"), ("IN", "India"), ("DE", "Germany")])
print("\nCountry Codes:")
print(country_codes)


# =============================================
# Accessing Dictionary Elements
# =============================================

# Accessing values by key
print("\nAccessing Elements:")
print("Student Name:", student["name"])  # John Doe
print("Student GPA:", student.get("gpa"))  # 3.8 (safer with .get())

# Handling missing keys
print("Phone Number:", student.get("phone", "N/A"))  # Returns 'N/A' instead of error

# Get all keys and values
print("\nAll Keys:", student.keys())
print("All Values:", student.values())
print("Key-Value Pairs:", student.items())


# =============================================
# Dictionary Methods
# =============================================

# 1. update() - Merges dictionaries
print("\nDictionary Methods:")
student.update({"minor": "Psychology", "year": "Senior"})
print("After update():", student)

# 2. pop() - Removes key and returns value
age = student.pop("age")
print(f"Removed Age: {age}, Updated Dict: {student}")

# 3. popitem() - Removes and returns last inserted item
last_item = student.popitem()
print(f"Removed Last Item: {last_item}, Updated Dict: {student}")

# 4. setdefault() - Gets value if exists, sets default if not
phone = student.setdefault("phone", "555-1234")
print(f"Phone Number (set default): {phone}")

# 5. clear() - Removes all items
temp_dict = {"a": 1, "b": 2}
temp_dict.clear()
print("After clear():", temp_dict)

# 6. copy() - Creates shallow copy
student_copy = student.copy()
print("\nDictionary Copy:", student_copy)


# =============================================
# Dictionary Operations
# =============================================

# Membership testing (checks keys)
print("\nOperations:")
print("Has 'name' key?", "name" in student)  # True
print("Has 'email' key?", "email" in student)  # False

# Length of dictionary
print("Number of items:", len(student))

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print("Squares Dictionary:", squares)


# =============================================
# Iterating Through Dictionaries
# =============================================

print("\nIterating through dictionary:")

# By keys (default)
print("Keys:")
for key in student:
    print(f"{key}: {student[key]}")

# By items (key-value pairs)
print("\nItems:")
for key, value in student.items():
    print(f"{key}: {value}")

# By values only
print("\nValues:")
for value in student.values():
    print(value)


# =============================================
# Best Use Cases for Dictionaries
# =============================================

print("\nWhen to Use Dictionaries:")

# 1. Storing related properties of an entity
print("\n1. Representing Objects/Entities:")
car = {
    "make": "Tesla",
    "model": "Model 3",
    "year": 2023,
    "features": ["Autopilot", "Electric", "Tech Package"]
}
print("Car Object:", car)

# 2. Counting occurrences (frequency tables)
print("\n2. Counting Elements:")
word = "mississippi"
letter_counts = {}
for letter in word:
    letter_counts[letter] = letter_counts.get(letter, 0) + 1
print("Letter Counts:", letter_counts)

# 3. Fast lookups (O(1) average time complexity)
print("\n3. Fast Lookups:")
phone_book = {
    "Alice": "555-1234",
    "Bob": "555-5678",
    "Charlie": "555-9012"
}
print("Bob's Number:", phone_book["Bob"])

# 4. Memoization (caching function results)
print("\n4. Memoization Example:")

def fibonacci(n, cache={0: 0, 1: 1}):
    if n not in cache:
        cache[n] = fibonacci(n-1) + fibonacci(n-2)
    return cache[n]

print("Fibonacci(10):", fibonacci(10))

# 5. Implementing graphs (adjacency lists)
print("\n5. Graph Representation:")
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"]
}
print("Graph Adjacency List:", graph)


# =============================================
# Dictionary vs Other Data Structures
# =============================================

print("\nDictionary vs Other Structures:")

# When to choose dictionaries:
print("- Need key-value associations")
print("- Need fast lookups by key (O(1))")
print("- Data is unordered (Python 3.7+ preserves insertion order but don't rely on it)")
print("- Need to represent real-world objects")

# When other structures might be better:
print("\nWhen lists/tuples might be better:")
print("- Need ordered collection (use lists)")
print("- Only need to store values without keys")
print("- Memory is critical (dicts have overhead)")

# When sets might be better:
print("\nWhen sets might be better:")
print("- Only need to track membership (no associated values)")
print("- Need set operations (unions, intersections)")
 
 #Best Scenarios to Use Dictionaries:
# 1.Representing Objects: When you need to store multiple related attributes of an entity (like a student, car, or product)

# 2.Frequency Counting: Creating counts of items (word frequencies, vote counting)

# 3.Fast Lookups: When you need O(1) average time complexity for accessing values

# 4.Memoization: Caching function results to avoid repeated computations

# 5.Graph Representations: As adjacency lists for graph data structures

# 6.Configuration Settings: Storing key-value configuration parameters

# 7.JSON-like Data: When working with data that naturally fits a key-value structure