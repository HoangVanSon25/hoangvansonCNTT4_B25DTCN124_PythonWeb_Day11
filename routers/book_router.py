from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas.book_schema import BookCreate, BookResponse, BookUpdate
from services import book_service

router = APIRouter(prefix="/api/v1/books", tags=["Books"])


@router.get("/search", response_model=List[BookResponse], status_code=status.HTTP_200_OK)
def search_books(
    query: str = Query(...,
                       description="Từ khóa tìm kiếm theo tiêu đề, tác giả hoặc thể loại"),
    db: Session = Depends(get_db)
):
    return book_service.search_books(db, query)


@router.get("/borrow-warning", response_model=List[BookResponse], status_code=status.HTTP_200_OK)
def get_borrow_warning(
    threshold: int = Query(5, description="Ngưỡng cảnh báo số lượng"),
    db: Session = Depends(get_db)
):
    return book_service.get_borrow_warning(db, threshold)


@router.get("/top-borrowed", response_model=List[BookResponse], status_code=status.HTTP_200_OK)
def get_top_borrowed(
    limit: int = Query(5, description="Lấy ra Top N sách"),
    db: Session = Depends(get_db)
):
    return book_service.get_top_borrowed(db, limit)


@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return book_service.create_book(db, book)


@router.get("", response_model=List[BookResponse], status_code=status.HTTP_200_OK)
def get_all_books(db: Session = Depends(get_db)):
    return book_service.get_all_books(db)


@router.get("/{id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def get_book(id: int, db: Session = Depends(get_db)):
    return book_service.get_book_by_id(db, id)


@router.put("/{id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def update_book(id: int, book: BookUpdate, db: Session = Depends(get_db)):
    return book_service.update_book(db, id, book)


@router.delete("/{id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
def delete_book(id: int, db: Session = Depends(get_db)):
    return book_service.delete_book(db, id)
