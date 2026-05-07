from pydantic import BaseModel, HttpUrl, EmailStr
from datetime import datetime
from typing import Optional

class Course(BaseModel):
    name: str
    instructor: str
    duration: float
    website: HttpUrl


class CourseResponse(Course):
    id: int
    creator_id: int

    class Config:
        orm_model= True


class UserModel(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogIn(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None