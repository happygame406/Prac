from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..core.security import verify_password, get_password_hash, create_access_token
from .. import models, schemas

router = APIRouter()

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=400, 
            detail="Неверный логин или пароль"
        )
    
    access_token = create_access_token(
        data={"sub": user.username, "role": user.role}
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "full_name": user.full_name,
            "role": user.role,
            "username": user.username
        }
    }

@router.post("/init-users")
def init_users(db: Session = Depends(get_db)):
    users_data = [
        {"username": "admin", "full_name": "Администратор", "password": "admin123", "role": "admin"},
        {"username": "manager", "full_name": "Менеджер", "password": "manager123", "role": "manager"},
        {"username": "seller", "full_name": "Продавец", "password": "seller123", "role": "seller"},
    ]
    
    created = 0
    for u in users_data:
        existing = db.query(models.User).filter(models.User.username == u["username"]).first()
        if not existing:
            hashed = get_password_hash(u["password"])
            db.add(models.User(
                username=u["username"],
                full_name=u["full_name"],
                hashed_password=hashed,
                role=u["role"]
            ))
            created += 1
    
    db.commit()
    return {"status": f"Готово! Создано {created} новых пользователей."}


# Добавь эту функцию для удобства (можно открывать в браузере)
@router.get("/init-users")
def init_users_get(db: Session = Depends(get_db)):
    return init_users(db)