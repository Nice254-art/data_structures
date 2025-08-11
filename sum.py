# Program to create a list of integers from user input and compute their sum

# Step 1: Get user input
input_string = input("Enter integers separated by spaces: ")

# Step 2: Convert input string to a list of integers
try:
    numbers = [int(num) for num in input_string.split()]
except ValueError:
    print("Error: Please enter only integers separated by spaces.")
    exit()

# Step 3: Compute the sum of the integers
total = sum(numbers)

# Step 4: Display the result
print(f"The list of numbers is: {numbers}")
print(f"The sum of these numbers is: {total}")