from fastapi import  HTTPException, status, Response, Depends, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from .. import oauth2
from ..database import get_db, engine
from ..models import User
from ..utils import hash_password, varify_password
from ..schema import UserLogIn
from datetime import timedelta

router= APIRouter(tags=['authentication'])

@router.post("/login")
def login(user_credential: OAuth2PasswordRequestForm= Depends(), db: Session= Depends(get_db)):
    user= db.query(User).filter(User.email == user_credential.username).first()

    if user == None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Invalid Credential!"
        )
    if varify_password(user_credential.password, user.password) == None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Invalid Credential!"
        )
    access_token= oauth2.create_access_token(
        data= {
            "user_id": user.id
        },
        expires_delta= timedelta(minutes= oauth2.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }