from fastapi import APIRouter
from data.books_API import (all_books, one_book, search_book,
                            BookOUT, BookIN, create_book, update_book,
                            delete_book)

router = APIRouter(tags=["books"])  # делим /docs на темы



@router.get("/books")
def get_all_books():
    return all_books()


@router.get("/books/{book_id}")
def get_one_book(book_id: int):
    return one_book(book_id)


@router.get("/books/search/{word}")
def get_search_book(word: str):
    return search_book(word)

@router.post("/books", response_model=BookOUT, status_code=201)
def post_create_book(body: BookIN):
    return create_book(body)


@router.put("/books/{book_id}")
def put_update_book(book_id: int, body: BookIN):
    return update_book(book_id, body)


@router.delete("/books/{book_id}", status_code=204)
def delete_one_book(book_id: int):
    return delete_book(book_id)



















