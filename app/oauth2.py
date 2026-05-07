from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta, timezone
from .schema import Token, TokenData
from .models import User
from .database import get_db
from sqlalchemy.orm import Session
from .config import settings

oauth2_scheme= OAuth2PasswordBearer(tokenUrl= 'login')

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode= data.copy()
    if expires_delta:
        expire= datetime.now(timezone.utc) + expires_delta
    else:
        expire= datetime.now(timezone.utc) + timedelta(minutes= 15)
    to_encode.update({
        "exp": expire
    })
    encode_jwt= jwt.encode(to_encode, SECRET_KEY, algorithm= ALGORITHM)

    return encode_jwt

def varify_access_token(toekn: str, credential_exception):
    try:
        payload= jwt.decode(toekn, SECRET_KEY, algorithms=[ALGORITHM])
        id: str= payload.get("user_id")
        
        if id is None:
            raise credential_exception
        token_data= TokenData(id=id)
    except InvalidTokenError:
        raise credential_exception
    return token_data

def current_user(token: str= Depends(oauth2_scheme), db: Session=Depends(get_db)):
    credential_exception= HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credential",
        headers={"WWW-Authenticate": "Bearer"}
    )
    token=  varify_access_token(token, credential_exception)
    user= db.query(User).filter(User.id == token.id).first()

    return user