from fastapi import FastAPI,Body

app = FastAPI()

class Book:
    def __init__(self,title,auther,category):
        self.title = title
        self.auther = auther
        self.category = category

books = [
    {'title':'abc1','author':'abc1','category':'c1'},
    {'title':'abc2','author':'abc2','category':'c1'},
    {'title':'abc3','author':'abc3','category':'c2'},
    {'title':'abc4','author':'abc4','category':'c3'}
]

@app.get('/')
def hello_message():
    return {"message":"Hello World !"}

@app.get('/books')
def get_all_books():
    return books

@app.get('/books/')
def get_all_books_by_category(category):
    ans = []
    for i in range(len(books)):
        if category in books[i]['category']:
            ans.append(books[i])
    return ans

@app.get("/books/{book_titles}")
async def read_book(book_titles : str):
    for book in books:
        if book.get('title').casefold() == book_titles.casefold():
            return book

@app.post('/books/create_book')
async def create_book(book = Body()):
    # it will add Request Body
    books.append(book)
    return {"message":"Book Added Successfully"}


@app.put('/books/update_book')
async def update_book(book = Body()):
    for i in range(len(books)):
        if books[i].get('title').casefold() == book.get('title').casefold():
            books[i] = book
    return {"message":"book updated successfully"}

@app.delete('/books/remove_book')
async def remove_book(book_title: str):
    for i in range(len(books)):
        if books[i].get('title').casefold() == book_title.casefold():
            books.pop(i)
            return {"message":f"The {book_title} book is removed"}
        else:
            return {"message":f"The {book_title} book not found"}