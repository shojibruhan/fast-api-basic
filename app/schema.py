from pydantic import BaseModel, HttpUrl

class Course(BaseModel):
    name: str
    instructor: str
    duration: float
    website: HttpUrl


class CourseResponse(Course):
    id: int

    class Config:
        orm_model= True