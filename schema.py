from pydantic import BaseModel, HttpUrl

class Course(BaseModel):
    name: str
    author: str
    duration: float
    website: HttpUrl