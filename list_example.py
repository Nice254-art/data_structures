# Original list of words
words = ["apple", "banana", "cat", "dog", "elephant", "fox", "giraffe"]

# List comprehension to filter words with odd number of characters
odd_length_words = [word for word in words if len(word) % 2 != 0]

# Display the results
print("Original word list:", words)
print("Words with odd number of characters:", odd_length_words)