from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session
from database import get_session
from models.user import User
from auth import get_user, authenticate_user, create_access_token, get_password_hash

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
async def register(user: User, db: Session = Depends(get_session)):
    if get_user(db, user.username):
        raise HTTPException(status_code=400, detail="Username already exists")
    user.password = get_password_hash(user.password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "username": user.username}

@router.post("/login")
async def login(user: User, db: Session = Depends(get_session)):
    user = authenticate_user(db, user.username, user.password)
    if not User:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer", "username": user.username}