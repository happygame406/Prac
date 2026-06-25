from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from datetime import date, timedelta
from typing import List, Optional
from ..core.database import get_db
from .. import models, schemas
import shutil
import os

router = APIRouter()

UPLOAD_DIR = "../uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.get("/", response_model=List[schemas.Game])
def get_games(db: Session = Depends(get_db), search: str = "", genre: Optional[str] = None, in_stock: bool = False):
    query = db.query(models.Game)
    
    if search:
        query = query.filter(or_(models.Game.title.ilike(f"%{search}%"), models.Game.description.ilike(f"%{search}%")))
    
    if genre:
        query = query.join(models.Genre).filter(models.Genre.name == genre)
    
    if in_stock:
        query = query.filter(models.Game.stock > 0)
    
    return query.all()

@router.post("/", response_model=schemas.Game)
def create_game(game: schemas.GameCreate, file: UploadFile = File(None), db: Session = Depends(get_db)):
    image_path = None
    if file:
        file_location = f"{UPLOAD_DIR}/{file.filename}"
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        image_path = f"/uploads/{file.filename}"
    
    db_game = models.Game(**game.dict(), image_path=image_path)
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game

@router.delete("/{game_id}")
def delete_game(game_id: int, db: Session = Depends(get_db)):
    game = db.query(models.Game).filter(models.Game.id == game_id).first()
    if not game:
        raise HTTPException(404, "Игра не найдена")
    
    if db.query(models.OrderItem).filter(models.OrderItem.game_id == game_id).first():
        raise HTTPException(400, "Нельзя удалить игру, которая есть в заказах")
    
    db.delete(game)
    db.commit()
    return {"status": "deleted"}