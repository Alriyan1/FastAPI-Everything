from sqlmodel import SQLModel,Field,create_engine,Session,Relationship,select

engine = create_engine("sqlite:///orm.db")

class Author(SQLModel,table=True):
    id: int = Field(default=None,primary_key=True)
    name: str = Field(max_length=50)
    email: str = Field(max_length=50)

    books: list["Book"] = Relationship(back_populates='author')


class Book(SQLModel,table=True):
    id: int = Field(default=None,primary_key=True)
    title: str = Field(max_length=100)
    content: str
    author_id: int = Field(foreign_key="author.id")

    author: Author = Relationship(back_populates='books')

SQLModel.metadata.create_all(engine)

# with Session(engine) as session:
#     author1 = Author(name="Alice",email="alice@example.com")
#     author2 = Author(name="Bob", email="bob@example.com")
#     book1 = Book(title="Alice's First Book",content="This is the content of Alice's first book.",author=author1)
#     book2 = Book(title="Alice's Second Book",content="This is the content of Alice's second book.",author=author1)
#     book3 = Book(title="Bob's First Book",content="This is the content of Bob's first book.",author=author2)

#     session.add_all([author1,author2,book1,book2,book3])
#     session.commit()

with Session(engine) as session:
    # statement = select(Book)
    # results = session.exec(statement)
    # for book in results:
    #     print(book)

    # statement = select(Book).where(Book.title == "Alice's First Book")
    # results = session.exec(statement).all()
    # for book in results:
    #     print(book)

    # statement = select(Book,Author).join(Author)
    # books_with_authors = session.exec(statement).all()

    # for book, author in books_with_authors:
    #     print(f"Book: {book.title},Author: {author.name}")
    

    # book_to_update = session.exec(select(Book).where(Book.title == "Alice's First Book")).first()
    # if book_to_update:
    #     book_to_update.title = "Alice's updated first book"
    #     session.add(book_to_update)
    #     session.commit()
    #     session.refresh(book_to_update)
    #     print(f"updated book: {book_to_update.title}")

    book_to_delete = session.exec(select(Book).where(Book.title == "Alice's updated first book")).first()
    if book_to_delete:
        session.delete(book_to_delete)
        session.commit()