"""
Module 3 Project: Library Management System
crud.py — Create, Read, Update, Delete operations

Your job: Implement every function below.
Import your models and engine from models.py.
"""

from models import engine, Book, Author, Member, Borrowing
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from datetime import date, timedelta


# ──────────────────────────────────────────
# CREATE
# ──────────────────────────────────────────

def add_book(title: str, isbn: str, year_published: int = None,
             available_copies: int = 1):
    """Add a new book to the database. Returns the created Book object."""
    # TODO: open a Session, create a Book, add + commit, return it

    with Session(engine) as session:
        book = Book(title=title, isbn=isbn, year_published=year_published, available_copies=available_copies)
        session.add(book)
        session.commit()
        session.refresh(book)

        return book


def add_author(name: str, bio: str = None):
    """Add a new author. Returns the created Author object."""
    # TODO: implement

    with Session(engine) as session:
        author = Author(name=name, bio=bio)
        session.add(author)
        session.commit()
        session.refresh(author)

        return author


def add_member(name: str, email: str):
    """
    Register a new member with today's date as membership_date.
    Returns the created Member object.
    """
    # TODO: implement

    with Session(engine) as session:
        member = Member(name=name, email=email, membership_date=date.today())
        session.add(member)
        session.commit()
        session.refresh(member)

        return member


def checkout_book(book_id: int, member_id: int):
    """
    Check out a book to a member.
    Decrements available_copies by 1 and sets checkout_date to today.
    Raises ValueError if available_copies == 0.
    Returns the created Borrowing object.
    """
    # TODO: implement

    with Session(engine) as session:
        book = session.get(Book, book_id)
        borrowing = Borrowing(book_id=book_id, member_id=member_id, checkout_date=date.today())

        if book.available_copies <= 0:
            raise ValueError("There are no more copies of this book to check out.")

        book.available_copies -= 1
        session.add(borrowing)
        session.commit()
        session.refresh(borrowing)

        return borrowing


# ──────────────────────────────────────────
# READ
# ──────────────────────────────────────────

def list_books():
    """Return a list of all Book objects."""
    # TODO: implement

    with Session(engine) as session:
        books = select(Book)

        return session.scalars(books).all()


def search_books_by_title(title: str):
    """Return books whose title contains the given string (case-insensitive)."""
    # TODO: implement

    with Session(engine) as session:
        books = select(Book).where(Book.title.ilike(f"%{title}%"))

        return session.scalars(books).all()


def find_books_by_author(author_name: str):
    """Return all books associated with an author whose name contains author_name."""
    # TODO: implement

    with Session(engine) as session:
        authors = select(Book).where(Book.authors.any(Author.name.ilike(f"%{author_name}%")))

        return session.scalars(authors).all()


def list_member_borrowings(member_id: int):
    """Return all active (unreturned) Borrowing objects for the given member."""
    # TODO: implement

    with Session(engine) as session:
        borrowings = select(Borrowing).where(Borrowing.member_id == member_id).where(Borrowing.return_date == None).options(selectinload(Borrowing.book))


        return session.scalars(borrowings).all()


def list_overdue_books(days: int = 14):
    """
    Return Borrowing objects where return_date is NULL and
    checkout_date is more than `days` days ago.
    """
    # TODO: implement

    max_checkout_day = date.today() - timedelta(days=days)

    with Session(engine) as session:
        borrowings = select(Borrowing).where(Borrowing.return_date == None).where(Borrowing.checkout_date < max_checkout_day).options(selectinload(Borrowing.book))

        return session.scalars(borrowings).all()


# ──────────────────────────────────────────
# UPDATE
# ──────────────────────────────────────────

def return_book(borrowing_id: int):
    """
    Mark a borrowing as returned.
    Sets return_date to today and increments book.available_copies by 1.
    Raises ValueError if the borrowing is not found or already returned.
    """
    # TODO: implement

    with Session(engine) as session:
        borrowing = session.get(Borrowing, borrowing_id)

        if borrowing is None:
            raise ValueError("The book was not found.")
        if borrowing.return_date != None:
            raise ValueError("The book has already been returned.")

        borrowing.book.available_copies += 1
        borrowing.return_date = date.today()
        session.commit()
        session.refresh(borrowing)

        return borrowing


def update_member_email(member_id: int, new_email: str):
    """Update the email address for a member. Returns the updated Member object."""
    # TODO: implement

    with Session(engine) as session:
        member = session.get(Member, member_id)
        member.email = new_email
        session.commit()
        session.refresh(member)

        return member


# ──────────────────────────────────────────
# DELETE
# ──────────────────────────────────────────

def delete_book(book_id: int):
    """
    Delete a book from the database.
    Raises ValueError if the book has any active (unreturned) borrowings.
    """
    # TODO: implement

    with Session(engine) as session:
        book = session.get(Book, book_id)

        if book.book_id is None:
            raise ValueError("This book ID does not exist.")

        for borrowing in book.borrowings:
            if borrowing.return_date is None:
                raise ValueError("This book has not been returned, therefore it cannot be deleted.")

        session.delete(book)
        session.commit()
    

def delete_member(member_id: int):
    """
    Delete a member from the database.
    Raises ValueError if the member has any active (unreturned) borrowings.
    """
    # TODO: implement

    with Session(engine) as session:
        member = session.get(Member, member_id)

        if member.member_id is None:
            raise ValueError("This member ID does not exist.")

        for borrowing in member.borrowings:
            if member.borrowings.return_date is None:
                raise ValueError("This member has unreturned books, they cannot be deleted.")

        session.delete(member)
        session.commit()
