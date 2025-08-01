"""
Library Management System with:
- Books
- Authors (one-to-many with books)
- Members
- Book loans (many-to-many between books and members with additional data)
"""

from datetime import datetime, timedelta
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship, sessionmaker
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    books = relationship("Book", back_populates="author")

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author_id = Column(Integer, ForeignKey('authors.id'))
    author = relationship("Author", back_populates="books")
    loans = relationship("Loan", back_populates="book")

class Member(Base):
    __tablename__ = 'members'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    loans = relationship("Loan", back_populates="member")

class Loan(Base):
    __tablename__ = 'loans'
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('books.id'))
    member_id = Column(Integer, ForeignKey('members.id'))
    loan_date = Column(Date, default=datetime.now)
    due_date = Column(Date, default=lambda: datetime.now() + timedelta(days=14))
    return_date = Column(Date)
    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")

# Setup
engine = create_engine('sqlite:///library.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()


# Add authors
author1 = Author(name="Chinua Achebe")
author2 = Author(name="Ngugi wa Thiong'o")
author3 = Author(name="Margaret Atwood")

# Add books
book1 = Book(title="Things Fall Apart", author=author1)
book2 = Book(title="No Longer at Ease", author=author1)
book3 = Book(title="The River Between", author=author2)
book4 = Book(title="Petals of Blood", author=author2)
book5 = Book(title="The Handmaid's Tale", author=author3)

session.add_all([author1, author2, author3, book1, book2, book3, book4, book5])
session.commit()


member1 = Member(name="Alice Wanjiku")
member2 = Member(name="Brian Otieno")

session.add_all([member1, member2])
session.commit()


loan1 = Loan(
    book=book1,
    member=member1,
    loan_date=datetime.now(),
    due_date=datetime.now() + timedelta(days=14)
)

loan2 = Loan(
    book=book3,
    member=member2,
    loan_date=datetime.now(),
    due_date=datetime.now() + timedelta(days=14)
)

session.add_all([loan1, loan2])
session.commit()

# Simulate returning the first book
loan1.return_date = datetime.now()
session.commit()

today = datetime.now().date()

overdue_loans = session.query(Loan).filter(
    Loan.return_date == None, Loan.due_date < today
).all()

for loan in overdue_loans:
    print(f"{loan.book.title} is overdue. Borrowed by {loan.member.name}. Due on {loan.due_date}")

def find_books_by_author(author_name):
    author = session.query(Author).filter_by(name=author_name).first()
    if author:
        for book in author.books:
            print(f"- {book.title}")
    else:
        print("Author not found.")

find_books_by_author("Ngugi wa Thiong'o")

def member_history(member_name):
    member = session.query(Member).filter_by(name=member_name).first()
    if member:
        for loan in member.loans:
            status = "Returned" if loan.return_date else "Not Returned"
            print(f"{loan.book.title} | Loaned on {loan.loan_date} | {status}")
    else:
        print("Member not found.")

member_history("Alice Wanjiku")
