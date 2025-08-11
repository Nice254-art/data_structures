# Function to get a set of integers from user input
def input_set(prompt):
    while True:
        try:
            input_str = input(prompt)
            numbers = {int(num) for num in input_str.split()}
            return numbers
        except ValueError:
            print("Please enter only integers separated by spaces. Try again.")

# Get the two sets from user
print("Enter integers separated by spaces for each set")
set1 = input_set("Enter first set of numbers: ")
set2 = input_set("Enter second set of numbers: ")

# Find the intersection
common_elements = set1 & set2  # or set1.intersection(set2)

# Display results
print("\nFirst set:", set1)
print("Second set:", set2)
print("Common elements:", common_elements if common_elements else "No common elements")