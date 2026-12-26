"""
Module 3 Project: Library Management System
main.py — Command-line interface

Your job: Implement each menu handler function below.
The main menu loop is already provided — just fill in the handlers.
"""

from models import init_db
from crud import (
    add_book,
    add_author,
    add_member,
    checkout_book,
    return_book,
    list_books,
    search_books_by_title,
    find_books_by_author,
    list_member_borrowings,
    list_overdue_books,
)


def handle_add_book():
    """Prompt for book details and add to the database."""
    # TODO: Use input() to collect title, isbn, year_published, available_copies

    title = input("Title of book: ")
    isbn = input("Book ISBN number: ")
    year_published = input("Year book was published: ")
    available_copies = input("Available copies: ")

    # TODO: Call add_book() and print a confirmation message

    add_book(
        title=title,
        isbn=isbn,
        year_published=year_published,
        available_copies=available_copies,
    )

    print("Book successfully added!")


def handle_add_member():
    """Prompt for member details and register in the database."""
    # TODO: Use input() to collect name and email

    member_name = input("Member's full name: ")
    member_email = input("Member's email address (e.g. example@email.com): ")

    # TODO: Call add_member() and print a confirmation message

    add_member(name=member_name, email=member_email)

    print("Member added successfully!")


def handle_search_books():
    """Prompt for a search term and display matching books."""
    # TODO: Prompt for a title keyword, call search_books_by_title(), print results

    title_keyword = input("Enter the title of your book: ")

    searched = search_books_by_title(title=title_keyword)

    if not searched:
        print("No books were found with the title you entered. Try again.")
    else:
        titles = [book.title for book in searched]
        text = "\n".join(titles)
        print("\nThese books were found in the database:")
        print(text)


def handle_checkout():
    """Prompt for book ID and member ID, then check out the book."""
    # TODO: Show available books (call list_books())
    # TODO: Prompt for book_id and member_id
    # TODO: Call checkout_book() and handle ValueError (book not available)

    print("Here are the available books for check out: ")
    books = list_books()
    for book in books:
        print(f"\nBook ID: {book.id}, Title: {book.title}, ISBN: {book.isbn}")

    book_id = input("Enter the book ID of the book you wish to check out: ")
    member_id = input("Enter your member ID: ")

    try:
        checked_out = checkout_book(book_id, member_id)
    except ValueError:
        print("Sorry, there are no more copies of this book.")
    else:
        print(
        f"Book ID {book_id} has been successfully checked out with Borrowing ID {checked_out.id}!"
        )


def handle_return():
    """Prompt for a borrowing ID and return the book."""
    # TODO: Prompt for borrowing_id, call return_book(), print confirmation

    borrowing_id = input("Enter the borrowing ID of the book you wish to return: ")

    try:
        return_book(borrowing_id)
    except ValueError:
        print("This book has already been returned.")
    else:
        print("Book has been returned successfully!")


def handle_member_borrowings():
    """Display all active borrowings for a member."""
    # TODO: Prompt for member_id, call list_member_borrowings(), print results

    member_id = input("Enter your member id: ")
    book_list = list_member_borrowings(member_id)

    if not book_list:
        print("No books borrowed yet!")

    print("List of borrowed books: ")
    for borrowing in book_list:
        print(f"Title: {borrowing.book.title}, Borrowing ID: {borrowing.id}")


def handle_overdue():
    """Display all overdue borrowings."""
    # TODO: Call list_overdue_books() and print results

    overdue = list_overdue_books()

    if not overdue:
        print("No overdue books!")

    for borrowing in overdue:
        print("Overdue books:")
        print(f"{borrowing.book.title}")


def main():
    init_db()

    while True:
        print("\n📚 Library Management System")
        print("1. Add a book")
        print("2. Add a member")
        print("3. Search books")
        print("4. Check out a book")
        print("5. Return a book")
        print("6. View member's borrowings")
        print("7. View overdue books")
        print("8. Exit")

        choice = input("\nChoose an option (1-8): ").strip()

        if choice == "1":
            handle_add_book()
        elif choice == "2":
            handle_add_member()
        elif choice == "3":
            handle_search_books()
        elif choice == "4":
            handle_checkout()
        elif choice == "5":
            handle_return()
        elif choice == "6":
            handle_member_borrowings()
        elif choice == "7":
            handle_overdue()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-8.")


if __name__ == "__main__":
    main()
