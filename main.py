from fastapi import FastAPI
from database import engine
from models import book_model
from routers import book_router

book_model.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management API - Hackathon",
    description="Ứng dụng quản lý thư viện với kiến trúc 4 lớp chuẩn",
    version="1.0.0"
)

app.include_router(book_router.router)
