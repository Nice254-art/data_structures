# Tuple of popular books by African authors
african_books = (
    "Things Fall Apart - Chinua Achebe (Nigeria)",
    "Half of a Yellow Sun - Chimamanda Ngozi Adichie (Nigeria)",
    "Americanah - Chimamanda Ngozi Adichie (Nigeria)",
    "We Need New Names - NoViolet Bulawayo (Zimbabwe)",
    "The Beautyful Ones Are Not Yet Born - Ayi Kwei Armah (Ghana)",
    "Nervous Conditions - Tsitsi Dangarembga (Zimbabwe)",
    "So Long a Letter - Mariama Bâ (Senegal)",
    "The Fishermen - Chigozie Obioma (Nigeria)",
    "Wizard of the Crow - Ngũgĩ wa Thiong'o (Kenya)",
    "Disgrace - J.M. Coetzee (South Africa)"
)

# Print header
print("Popular Books by African Authors:\n")

# Print each book with a number using enumerate
for i, book in enumerate(african_books, 1):
    print(f"{i}. {book}")