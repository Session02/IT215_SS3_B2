from fastapi import FastAPI
app = FastAPI()

books = [
  {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
  },
  {
    "id": 2,
    "title": "Web API Design",
    "author": "Tran Van B",
    "category": "web",
    "year": 2021,
    "is_available": False
  }
]

@app.get("/available_books", tags=["Get Books Available"])
def get_available_books():
    available_books = [b for b in books if b.get('is_available') == True]
    return available_books

@app.get("/borrowed_books", tags=["Get Books Borrowed"])
def get_borrowed_books():
    borrowed_books = [b for b in books if b.get('is_available') == False]
    return borrowed_books