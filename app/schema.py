from pydantic import BaseModel, HttpUrl, EmailStr
from datetime import datetime

class Course(BaseModel):
    name: str
    instructor: str
    duration: float
    website: HttpUrl


class CourseResponse(Course):
    id: int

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
