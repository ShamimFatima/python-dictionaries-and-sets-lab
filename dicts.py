# Creating a book dictionary
book = {
    "title": "To Kill a Mockingbird",
    "author": "Harper Lee",
    "year_published": 1960
}

print(book)

# Accessing dictionary values
author_name = book["author"]
print(f"The author of the book is: {author_name}")

# Updating dictionary values
book["year_published"] = 1961
print("Updated year:", book["year_published"])
assert book["year_published"] == 1961

# Adding a new key-value pair
book["genre"] = "Fiction"
print("Genre:", book["genre"])

assert "genre" in book
print("Keys:", list(book.keys()))
