from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas import ItemCreate, ItemOut
from database import get_db
from models import Item, User
from routers.auth import get_current_user

# ✅ УБРАЛИ /api из префикса!
router = APIRouter(prefix="/wishlist", tags=["wishlist"])

@router.post("/", response_model=ItemOut)  # ✅ /wishlist/
def add_wishlist_item(
    item: ItemCreate, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    db_item = Item(**item.dict(), user_id=current_user.id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/", response_model=List[ItemOut])  # ✅ /wishlist/
def get_wishlist(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    items = db.query(Item).filter(Item.user_id == current_user.id).all()
    return items

@router.delete("/{item_id}")  # ✅ /wishlist/{item_id}
def delete_item(
    item_id: int, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    item = db.query(Item).filter(
        Item.id == item_id, 
        Item.user_id == current_user.id
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"message": "Item deleted"}

@router.put("/{item_id}", response_model=ItemOut)  # ✅ /wishlist/{item_id}
def update_item(
    item_id: int, 
    item_update: ItemCreate, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    item = db.query(Item).filter(
        Item.id == item_id, 
        Item.user_id == current_user.id
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    for field, value in item_update.dict().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item
