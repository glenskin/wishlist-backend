from fastapi import FastAPI
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logging

from database import engine, Base
from routers.auth import router as auth_router  # ✅ импортирован как auth_router
from routers.wishlist import router as wishlist_router  # ✅ импортирован как wishlist_router
import models

Base.metadata.create_all(bind=engine)
print("✅ Tables created: users, items")

app = FastAPI(title="Wishlist API", docs_url="/docs")

# ❌ БЫЛО (ошибка!):
# app.include_router(auth.router, prefix="/auth", tags=["auth"])
# app.include_router(wishlist.router, prefix="/wishlist", tags=["wishlist"])

# ✅ СТАЛО:
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(wishlist_router, prefix="/wishlist", tags=["wishlist"])

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/debug")
def debug():
    return {"status": "OK", "auth": "Authorization: Bearer <JWT>"}

@app.get("/test")
def test():
    return {"message": "API works!"}


logging.basicConfig()
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)

