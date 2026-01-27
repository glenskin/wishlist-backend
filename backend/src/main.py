from fastapi import FastAPI
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logging

from database import engine, Base
from routers.auth import router as auth_router
from routers.wishlist import router as wishlist_router
import models

Base.metadata.create_all(bind=engine)  # Создание таблиц здесь
print("✅ Tables created: users, items")

app = FastAPI(title="Wishlist API", docs_url="/docs")  # ✅ http://localhost:8000/docs

app.include_router(auth_router)
app.include_router(wishlist_router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/debug")
def debug():
    return {"status": "OK", "auth": "Authorization: Bearer <JWT>"}  # ✅ Реальность

logging.basicConfig()
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)
