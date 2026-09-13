from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI()


# ============================================================
# DOMAIN / DATABASE-LIKE MODEL
# ============================================================

class Book:
    def __init__(
        self,
        id: int,
        title: str,
        author: str,
        description: str,
        rating: float,
        published_date:int
    ):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

# ============================================================
# REQUEST SCHEMAS
# ============================================================

class BookCreate(BaseModel):
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: float = Field(gt=0, le=5)
    published_date:int = Field(gt=1999,lt=2031)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new book",
                "author": "Name of Author",
                "description": "A new description of the book",
                "rating": 5,
                "published_date": 1999
            }
        }
    }


class BookUpdate(BaseModel):
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: float = Field(gt=0, le=5)
    published_date:int = Field(gt=1999,lt=2031)


# ============================================================
# DATA
# ============================================================

books = [
    Book(
        1,
        "The Python Core",
        "Dr. Rajshkhar",
        "This book covers basic to advanced concepts of Python",
        4.7,
        2001
    ),

    Book(
        2,
        "The Java Core",
        "Dr. Rajshkhar",
        "This book covers basic to advanced concepts of Java",
        5,
        1999
    ),

    Book(
        3,
        "The PHP Core",
        "Dr. Rajshkhar",
        "This book covers basic to advanced concepts of PHP",
        4.3,
        2005
    ),

    Book(
        4,
        "The ML Core",
        "Dr. Jayshankr",
        "This book covers basic to advanced concepts of ML",
        4.5,
        2010
    ),

    Book(
        5,
        "The DL Core",
        "Dr. Jayshankr",
        "This book covers basic to advanced concepts of DL",
        4.2,
        2015
    ),

    Book(
        6,
        "The English Core",
        "Dr. R.D Sharma",
        "This book covers basic to advanced concepts of English",
        4.9,
        2020
    ),

    Book(
        7,
        "The Ruby Core",
        "Dr. Rajshkhar",
        "This book covers basic to advanced concepts of Ruby",
        2.1,
        2021
    ),

    Book(
        8,
        "The C&C++ Core",
        "Dr. Rajshkhar",
        "This book covers basic to advanced concepts of C&C++",
        3.4,
        2026
    ),

    Book(
        9,
        "The Git & GitHub Core",
        "Dr. Rajshkhar",
        "This book covers basic to advanced concepts of Git & GitHub",
        1.9,
        2028
    ),

    Book(
        10,
        "The Big Data Core",
        "Dr. Jayshankr",
        "This book covers basic to advanced concepts of Big Data",
        1.4,
        2013
    ),

    Book(
        11,
        "The DBMS Core",
        "Dr. Jayshankr",
        "This book covers basic to advanced concepts of DBMS",
        5,
        2016
    ),

    Book(
        12,
        "The GenAI or AgenticAI Core",
        "Dr. R.D Sharma",
        "This book covers basic to advanced concepts of GenAI",
        3.3,
        2026
    )
]


# ============================================================
# GET ALL BOOKS
# ============================================================

@app.get("/books")
async def get_all_books():
    return books


# ============================================================
# GET BOOK BY ID
# ============================================================

@app.get("/books/{book_id}")
async def get_book_by_id(book_id: int):

    for book in books:

        if book.id == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# ============================================================
# GET BOOKS BY RATING
# ============================================================

@app.get("/books/rating/")
async def get_books_by_rating(rating: float):

    rating_list = []

    for book in books:

        if book.rating >= rating and book.rating < rating + 1:
            rating_list.append(book)

    return rating_list


# ============================================================
# GET BOOKS BY AUTHOR
# ============================================================

@app.get("/books/author/")
async def get_books_by_author(author: str):

    author_list = []

    for book in books:

        if book.author == author:
            author_list.append(book)

    return author_list

@app.get('/books/publish/')
async def get_books_by_publishyear(published_date:int):
    publish_list = []
    for book in books:
        if book.published_date == published_date:
            publish_list.append(book)
    return publish_list


# ============================================================
# CREATE BOOK
# ============================================================

@app.post("/books", status_code=201)
async def create_book(book_req: BookCreate):

    # Generate new ID
    if len(books) > 0:
        new_id = books[-1].id + 1
    else:
        new_id = 1

    # Create Book object
    new_book = Book(
        id=new_id,
        title=book_req.title,
        author=book_req.author,
        description=book_req.description,
        rating=book_req.rating,
        published_date=book_req.published_date
    )

    # Add Book object to list
    books.append(new_book)

    return {
        "message": "Book created successfully",
        "book": new_book
    }


# ============================================================
# UPDATE BOOK
# ============================================================

@app.put("/books/{book_id}")
async def update_book(
    book_id: int,
    book_req: BookUpdate
):

    for i in range(len(books)):

        if books[i].id == book_id:

            updated_book = Book(
                id=book_id,
                title=book_req.title,
                author=book_req.author,
                description=book_req.description,
                rating=book_req.rating,
                published_date=book_req.published_date
            )

            books[i] = updated_book

            return {
                "message": "Book updated successfully",
                "book": updated_book
            }

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# ============================================================
# DELETE BOOK
# ============================================================

@app.delete("/books/{book_id}")
async def delete_book(book_id: int):

    for i in range(len(books)):

        if books[i].id == book_id:

            deleted_book = books.pop(i)

            return {
                "message": "Book deleted successfully",
                "book": deleted_book
            }

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )
