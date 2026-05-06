from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from sqlalchemy.orm import Session
from .. import models
from ..utils import hash_password
from ..schema import UserModel, UserResponse
from ..database import get_db, engine

router= APIRouter(
    prefix= "/users",
    tags= ['users']
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model= UserResponse)
def create_user(user: UserModel, db: Session= Depends(get_db)):
    if db.query(models.User).filter(models.User.email == user.email).first():
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= f"Email Already Exists"
        )
    hashed_password= hash_password(user.password)
    user.password= hashed_password
    new_user= models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user



@router.get("/")
def get_users(user: UserModel, db: Session=Depends(get_db)):
    users= db.query(models.User).all()

    return users
