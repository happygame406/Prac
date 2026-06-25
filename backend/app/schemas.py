from pydantic import BaseModel
from datetime import date
from typing import List, Optional

class GenreBase(BaseModel):
    name: str

class Genre(GenreBase):
    id: int
    class Config:
        from_attributes = True

class PublisherBase(BaseModel):
    name: str

class Publisher(PublisherBase):
    id: int
    class Config:
        from_attributes = True

class GameBase(BaseModel):
    title: str
    description: Optional[str] = None
    genre_id: int
    publisher_id: int
    release_date: date
    price: float
    rating: float
    stock: int
    is_digital: bool = False

class GameCreate(GameBase):
    pass

class Game(GameBase):
    id: int
    image_path: Optional[str] = None
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str
    full_name: str
    role: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class OrderItemBase(BaseModel):
    game_id: int
    quantity: int

class OrderBase(BaseModel):
    customer_name: str
    delivery_date: Optional[date] = None
    items: List[OrderItemBase]

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: int
    order_date: date
    status: str
    total_amount: float
    class Config:
        from_attributes = True