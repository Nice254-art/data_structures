# ---------------------------
# Python List Demonstration
# ---------------------------

# 1. Creating Lists
numbers = [10, 20, 30]  # List of integers
mixed_list = [1, 2.5, "Python", True]  # List with different data types
print("Numbers:", numbers)
print("Mixed List:", mixed_list)

# 2. Accessing List Elements (Indexing)
languages = ["Python", "Java", "C++", "JavaScript"]
print("\nFirst language (index 0):", languages[0])  # Index starts at 0
print("Last language (index 3):", languages[3])

# 3. Slicing Lists
my_list = [0, 1, 2, 3, 4, 5, 6]
print("\nSlicing from index 2 to 4:", my_list[2:5])  # [2, 3, 4]
print("Slicing from index 5 to end:", my_list[5:])  # [5, 6]
print("All items (full slice):", my_list[:])  # Copy of the whole list

# 4. Adding Elements to a List
# Using append() - adds a single item at the end
numbers.append(32)
print("\nAfter append(32):", numbers)

# Using extend() - adds all elements from another list
prime_numbers = [2, 3, 5]
even_numbers = [2, 4, 6]
prime_numbers.extend(even_numbers)
print("After extend():", prime_numbers)

# 5. Changing List Items
languages[2] = "C#"
print("\nAfter changing index 2 to 'C#':", languages)

# 6. Removing Elements from a List
# Using del()
del languages[1]  # Removes element at index 1
print("\nAfter del index 1:", languages)

# Using remove() - removes the first occurrence of a value
languages.remove("Python")
print("After remove('Python'):", languages)

# 7. Iterating Through a List
print("\nIterating through my_list:")
for item in my_list:
    print(item, end=" ")

# 8. List Comprehension
# Create a list where each item is 2 raised to the power of x for x in range(5)
powers_of_two = [2 ** x for x in range(5)]
print("\n\nList comprehension (powers of 2):", powers_of_two)
