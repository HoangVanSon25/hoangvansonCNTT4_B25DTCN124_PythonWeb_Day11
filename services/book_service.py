from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status
from models.book_model import BookModel
from schemas.book_schema import BookCreate, BookUpdate


def create_book(db: Session, book: BookCreate):
    new_book = BookModel(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def get_all_books(db: Session):
    return db.query(BookModel).all()


def get_book_by_id(db: Session, book_id: int):
    book = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách với ID này"
        )
    return book


def update_book(db: Session, book_id: int, book_update: BookUpdate):
    book = get_book_by_id(db, book_id)
    update_data = book_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book_id: int):
    book = get_book_by_id(db, book_id)
    db.delete(book)
    db.commit()
    return book


def search_books(db: Session, query: str):
    search_pattern = f"%{query}%"
    return db.query(BookModel).filter(
        or_(
            BookModel.title.ilike(search_pattern),
            BookModel.author.ilike(search_pattern),
            BookModel.category.ilike(search_pattern)
        )
    ).all()


def get_borrow_warning(db: Session, threshold: int):
    return db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()


def get_top_borrowed(db: Session, limit: int):
    return db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()
