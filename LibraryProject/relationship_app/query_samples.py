from relationship_app.models import Author, Book, Library, Librarian

# 1. Query all books by a specific author
def get_books_by_author(author_name):
    author = Author.objects.get(name=author_name)
    books = author.books.all()
    print(f"Books by {author_name}:")
    for book in books:
        print(f"- {book.title}")

# 2. List all books in a specific library
def get_books_in_library(library_name):
    library = Library.objects.get(name=library_name)
    books = library.books.all()
    print(f"Books in {library_name} Library:")
    for book in books:
        print(f"- {book.title}")

# 3. Retrieve the librarian for a specific library
def get_librarian_for_library(library_name):
    library = Library.objects.get(name=library_name)
    librarian = library.librarian
    print(f"The librarian for {library_name} Library is: {librarian.name}")

if __name__ == "__main__":
    # Test the queries
    get_books_by_author("George Orwell")  # Replace with an actual author name
    get_books_in_library("Central Library")  # Replace with an actual library name
    get_librarian_for_library("Central Library")  # Replace with an actual library name
