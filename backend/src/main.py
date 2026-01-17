from fastapi import FastAPI
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import engine, Base
from routers.auth import router as auth_router
from routers.wishlist import router as wishlist_router
from models import Base as ModelsBase  # Для create_all

Base.metadata.create_all(bind=engine)  # Создание таблиц здесь

app = FastAPI(title="Wishlist API")
app.include_router(auth_router)
app.include_router(wishlist_router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/debug")
def debug():
    return {"status": "OK", "auth": "X-User-Id header"}
