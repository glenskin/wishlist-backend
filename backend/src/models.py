from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base  # Только этот Base! Убираем declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    category = Column(String(50))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

