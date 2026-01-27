from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from schemas import ItemCreate, ItemOut  # Absolute!
from database import get_db
from models import Item, User
from routers.auth import get_current_user  # Из src/auth.py
#from auth import get_current_user

router = APIRouter(prefix="/api", tags=["wishlist"])

@router.post("/wishlist", response_model=ItemOut)
def add_wishlist_item(item: ItemCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_item = Item(**item.dict(), user_id=current_user.id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# Пример для GET /wishlist
@router.get("/wishlist", response_model=List[ItemOut])  # ← вот тут главное изменение
def get_wishlist(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    items = db.query(Item).filter(Item.user_id == current_user.id).all()
    return items


router.delete("/wishlist/{item_id}")
def delete_item(item_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Item).filter(
        Item.id == item_id, 
        Item.user_id == current_user.id  # ✅ Только свои товары!
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"message": "Item deleted"}

@router.put("/wishlist/{item_id}", response_model=ItemOut)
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
