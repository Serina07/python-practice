# Book Management System

# create an empty list to store books
book_list = []

# function to add a book to the list
def addBook(title, author):
  # using strip() to remove any whitespace and title() to capitalize the first letter
  title = title.strip().title()
  author = author.strip().title()

  for book in book_list:
    # casefold() to make the comparison case-insensitive
    if book[0].casefold() == title.casefold() and book[1].casefold() == author.casefold():
      print(f"The book '{title}' is already in the list.")
      return
  book_list.append((title, author))
  print(f"{title} by {author} is added successfully.")

# function to remove a book from the list
def removeBook(title):
  title = title.strip().title()

  for book in book_list:
    if book[0].casefold() == title.casefold():
      book_list.remove(book)
      print(f"{book[0]} has been removed successfully.")
      return
  print(f"{title} is not in the list.")

# fucnction to search for a book in the list
def searchBooks(title, author):
  title = title.strip().title()
  author = author.strip().title()

  for book in book_list:
    if book[0].casefold() == title.casefold() and book[1].casefold() == author.casefold():
      print(f"Book found: {book[0]} by {book[1]}.")
      return
  print(f"{title} by {author} is not in the list.")

# display all books in the list
def displayBooks():
  if not book_list:
    print("The list is empty.")
  else:
    print("Books in the list are: ")
    for book in book_list:
      print(f"{book[0].title()} by {book[1].title()}.")

# main function to run the program
def main():
  while True:
    print("\nBook Management System")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Display Books")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
      title = input("Enter the book title: ")
      author = input("Enter the author: ")
      addBook(title, author)
    elif choice == '2':
      title = input("Enter the book title to remove: ")
      removeBook(title)
    elif choice == '3':
      title = input("Enter the book title to search: ")
      author = input("Enter the author to search:")
      if not title or not author:
        print("Both title and author are required.")
      else:
       searchBooks(title, author)
    elif choice == '4':
      displayBooks()
    elif choice == '5':
      print("Exiting the program.")
      break
    else:
      print("Invalid choice. Please try again.")
      
# run the main function 
main()