books = {
    101: "Python",
    102: "Java",
    103: "C Programming"
}

# Set
book_ids = set(books.keys())

# Queue
queue = []

# Stack
history = []

# Add Book
book_id = int(input("Enter Book ID: "))
name = input("Enter Book Name: ")

if book_id not in book_ids:
    books[book_id] = name
    book_ids.add(book_id)
    print("Book Added")
else:
    print("Book Already Exists")

# Search Book
search_id = int(input("Enter Book ID to Search: "))

if search_id in books:
    print("Book Found:", books[search_id])
    history.append(books[search_id])
else:
    print("Book Not Found")

# Queue
queue.append("Student 1")
print("Queue:", queue)

# Stack
history.append("Python")
print("Stack:", history)

# Linked List
a = ["Python", "Java", "C"]
print("Linked List:", a)

# Tree
tree = {
    "Library": ["Programming", "Science", "Maths"]
}
print("Tree:", tree)