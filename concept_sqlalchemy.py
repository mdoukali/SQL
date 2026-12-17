from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

# - create_engine helps us connect SQLAlchemy to our database
# - String helps us define string columns
# - select helps us retrieve information later
# - DeclarativeBase allows us to create a class that represents a table in our database, mapped_column
# - Session allows us to interact with our database

from typing import Optional
from datetime import datetime

# - Optional allows us to creates that have no values
# - datetime allows us to work with various date formats

# What is an ORM?
# - ORM = Object Relational Mapper

# Python                            Database
# Class                             Table
# Object                            Row
# Attribute                         Column

# A python class can represent a database table
# A python object can represent a row inside a database table
# An attribute on that object can represent a column

# Three Pieces to a SQLAlchemy application
# 1. The Engine - the connection to your database
# 2. The Models - Python classes that define your table structure
# 3. The Session - Your workspace for making changes

# --- Guided Example ---

# --- Engine: connects to a SQLite database file ---
engine = create_engine(
    "sqlite:///blog.db",
    echo=True   # Prints the SQL that SQLAlchemy generates (great for learning)
)

# --- Base class: all models inherit from this ---
class Base(DeclarativeBase):
    pass

class Author(Base):
    __tablename__ = "authors"   # The actual table name in the database, tells SQLAlchemy what to name the table (convention is lowercase, plural)

    id: Mapped[int]  = mapped_column(primary_key=True)  # Mapped[int] - Type annotation saying this column holds integers, mapped_column(primary_key=True) this is the primary key
    name: Mapped[str] = mapped_column(String(100), nullable=False) # auto-incrementing by default in SQLite, String(100) is an optional length hint (SQLite doesn't enforce string length, but PostgreSQL does, so it's good to practice)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False) # nullable=False - This column cannot by NULL (maps to SQL NOT NULL), unique=True means that no two rows can have the same value (maps to SQL UNIQUE)
    bio: Mapped[Optional[str]] = mapped_column(String(500)) # Optional - can be NULL

    # This helps when you print an Author object
    def __repr__(self) -> str:  # __repr__ is not required in SQLAlchemy, by makes debugging much easier
        return f"Author(id={self.id}, name='{self.name}', email='{self.email}')"

class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(nullable=False)    # TEXT - no length limit
    published: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)

    def __repr__(self) -> str:
        status = "published" if self.published else "draft"
        return f"Post(id={self.id}, title='{self.title}', status={status})"

# Notice default=False and default=datetime.now — these set Python-side defaults. If you create a Post without specifying published, it defaults to False. [VERIFY: datetime.now without parentheses — confirm this works correctly as a callable default in SQLAlchemy 2.0]

# This creates all tables that inherit from Base
Base.metadata.create_all(engine)
print("\nTables created successfully!")

# Create a session
# Create a session
with Session(engine) as session:
    # Create Author objects — just regular Python objects
    alice = Author(name="Alice Park", email="alice@blog.com", bio="Python enthusiast")
    bob = Author(name="Bob Martinez", email="bob@blog.com")  # bio is optional

    # Add them to the session
    session.add(alice)
    session.add(bob)

    # Create posts
    post1 = Post(title="Getting Started with Python", content="Python is a great language...")
    post2 = Post(title="SQL vs NoSQL", content="When to use each...", published=True)

    session.add_all([post1, post2])  # add_all for multiple objects

    # Commit — this is when the INSERT statements actually run
    session.commit()

    print(f"\\nCreated: {alice}")
    print(f"Created: {bob}")
    print(f"Created: {post1}")
    print(f"Created: {post2}")

with Session(engine) as session:
    # Get all authors
    print("\\n=== All Authors ===")
    authors = session.query(Author).all()
    for author in authors:
        print(f"  {author}")

    # Get a specific author by email
    print("\\n=== Find by Email ===")
    alice = session.query(Author).filter_by(email="alice@blog.com").first()
    print(f"  Found: {alice}")
    print(f"  Bio: {alice.bio}")

    # Get published posts only
    print("\\n=== Published Posts ===")
    published = session.query(Post).filter_by(published=True).all()
    for post in published:
        print(f"  {post}")