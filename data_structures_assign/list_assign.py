# Create an empty list
my_list = []

# Verify it's empty
print(my_list)  # Output: []
print(type(my_list))  # Output: <class 'list'>
print(len(my_list))  # Output: 0

# Append elements one by one
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Display the result
print(my_list)  # Output: [10, 20, 30, 40]


# Insert 15 at the second position (index 1)
my_list.insert(1, 15)
print(my_list)

# Extend with new elements
my_list.extend([50, 60, 70])

# Result
print(my_list)  # Output: [10, 15, 20, 30, 40, 50, 60, 70]

# Remove the last element
my_list.pop()  # Removes and returns the last element (70 in this case)

# Result
print(my_list)  # Output: [10, 15, 20, 30, 40, 50, 60]

# Sort the list in ascending order (in-place)
my_list.sort()

# Result
print(my_list)  # Output: [10, 15, 20, 30, 40, 50, 60] (already sorted in this case)

# Find the index of 30
index = my_list.index(30)

# Print the result
print(f"The index of 30 is: {index}")  # Output: The index of 30 is: 3
