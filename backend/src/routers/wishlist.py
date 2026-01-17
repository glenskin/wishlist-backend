from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from schemas import ItemCreate, ItemOut  # Absolute!
from database import get_db
from models import Item, User
from auth import get_current_user  # Из src/auth.py

router = APIRouter(prefix="/api", tags=["wishlist"])

@router.post("/wishlist", response_model=ItemOut)
def add_wishlist_item(item: ItemCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_item = Item(**item.dict(), user_id=current_user.id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/wishlist", response_model=List[ItemOut])
def get_wishlist(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    items = db.query(Item).filter(Item.user_id == current_user.id).all()
    return items
