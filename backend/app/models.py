from sqlalchemy import Column, Integer, String, Float, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import date

from app.core.database import Base

class Genre(Base):
    __tablename__ = 'genres'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    games = relationship("Game", back_populates="genre")

class Publisher(Base):
    __tablename__ = 'publishers'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    games = relationship("Game", back_populates="publisher")

class Game(Base):
    __tablename__ = 'games'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    genre_id = Column(Integer, ForeignKey('genres.id'))
    publisher_id = Column(Integer, ForeignKey('publishers.id'))
    release_date = Column(Date)
    price = Column(Float)
    rating = Column(Float)
    stock = Column(Integer, default=0)
    is_digital = Column(Boolean, default=False)
    image_path = Column(String)
    
    genre = relationship("Genre", back_populates="games")
    publisher = relationship("Publisher", back_populates="games")
    order_items = relationship("OrderItem", back_populates="game")

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    full_name = Column(String)
    hashed_password = Column(String, nullable=False)
    role = Column(String, nullable=False)  # guest, seller, manager, admin
    is_active = Column(Boolean, default=True)

class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, index=True)
    order_date = Column(Date, default=date.today)
    delivery_date = Column(Date)
    customer_name = Column(String)
    status = Column(String, default="new")
    total_amount = Column(Float)
    
    items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    game_id = Column(Integer, ForeignKey('games.id'))
    quantity = Column(Integer)
    
    order = relationship("Order", back_populates="items")
    game = relationship("Game", back_populates="order_items")