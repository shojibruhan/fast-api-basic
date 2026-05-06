from fastapi import FastAPI, HTTPException, status, Response, Depends
from fastapi.responses import JSONResponse
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from . import models
from sqlalchemy.orm import Session
from .database import get_db, engine
from .schema import Course, CourseResponse, UserModel, UserResponse
from typing import List
from .utils import hash_password



app= FastAPI()

models.Base.metadata.create_all(bind= engine)


# database conncetion
while True:
    try:
        conn= psycopg2.connect(
            host = 'localhost', 
            database= 'fastapi', 
            user='postgres', 
            password='1234',
            cursor_factory=RealDictCursor
            )
        cursor= conn.cursor()
        print("🟢 Successfully Connected to databse!")
        break
    except Exception as error:
        print("❌ Database Connection Failed! ❌ ")
        print("error: ", error)
        time.sleep(2)

    



@app.get("/")
def home():
    return {
        "message": "Heeello world"
    }

# POST a item (CREATE)

# @app.post("/items")
# def create_post(post: Course):
#     cursor.execute(""" INSERT INTO 
#                    course(name, instructor, duration, website) 
#                    VALUES(%s, %s, %s, %s) RETURNING * """, 
#                    (post.name, post.instructor, post.duration, str(post.website)))
#     new_post = cursor.fetchone()
#     conn.commit()
#     return {
#         "message": "Saved Successfully!",
#         "Courses": new_post
#     }


@app.post("/courses", response_model=CourseResponse)
def course_course(course: Course, db: Session = Depends(get_db)):
    # new_course= models.Course(
    #     name= course.name,
    #     instructor= course.instructor,
    #     duration= course.duration,
    #     website= str(course.website)
    # )
    new_course= models.Course(**course.model_dump())
    new_course.website= str(course.website)
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course



# GET all items (READ)

# @app.get("/items")
# def items():
#     cursor.execute(""" select * from course """)
#     data= cursor.fetchall()
#     return {
#         "Courses": data
#     }

# @app.get("/courses")
@app.get("/courses", response_model=List[CourseResponse])
def get_all_courses(db: Session= Depends(get_db)):
    courses= db.query(models.Course).all()

    return courses



# GET a single item

# @app.get("/items/{id}")
# def get_single_item(id: int):
#     cursor.execute(""" SELECT * FROM course WHERE id = %s """, (str(id),))
#     item= cursor.fetchone()
#     if not item:
#         raise HTTPException(
#             status_code= status.HTTP_404_NOT_FOUND,
#             detail = f"Course with id {id} was not found!" 
#         )
#     return {
#         "Course Item" : item
#     }

@app.get("/courses/{id}", response_model= CourseResponse)
def get_single_course(id: int, db: Session= Depends(get_db)):
    course= db.query(models.Course).filter(models.Course.id == id).first()

    if not course:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = f"Course with id {id} was not found!"
        )
    return course


# Update an item (UPDATE an item)

# @app.put("/items/{id}")
# def update_items(id: int, course: Course):
#     cursor.execute("""UPDATE course SET
#                    name=%s, instructor=%s, duration=%s, website=%s WHERE id= %s RETURNING *
#                    """,
#                    (course.name, course.instructor, course.duration, str(course.website), str(id))
#                    )
#     update_course= cursor.fetchone()
#     conn.commit()

#     if update_course == None:
#         raise HTTPException(
#             status_code= status.HTTP_404_NOT_FOUND,
#             detail = f"Course with id {id} was not found!"
#         )
#     return {
#         "updated course": update_course
#     }

@app.put("/courses/{id}", response_model= CourseResponse)
def update_course(id: int, updated_course: Course, db: Session= Depends(get_db)):
    course_query= db.query(models.Course).filter(models.Course.id == id)
    course= course_query.first()
    if course == None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= f"Course with id {id} was not found!"
        )
    updated_data= updated_course.model_dump()
    updated_data["website"]= str(updated_data["website"])
    course_query.update(updated_data, synchronize_session=False)
    db.commit()
    db.refresh(course)
    return course



# Delete a single item


# @app.delete("/items/{id}")
# def delete_items(id: int):
#     cursor.execute("""
#     DELETE FROM course WHERE id=%s returning *
#  """, ((str(id),)))
#     deleted_course= cursor.fetchone()
#     conn.commit()

#     if deleted_course == None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail = f"Course with id {id} was not found!"
#             )
#     # return Response(status_code=status.HTTP_404_NOT_FOUND)
#     return JSONResponse(status_code= status.HTTP_404_NOT_FOUND, content={
#         "message": f"course with id: {id} deleted sucessfully!"
#     })

@app.delete("/courses/{id}")
def delete_course(id: int, db: Session= Depends(get_db)):
    course_query= db.query(models.Course).filter(models.Course.id == id)
    course= course_query.first()

    if course == None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= f"Course with id: {id} was not found!"
        )
    course_query.delete(synchronize_session= False)
    db.commit()
    return JSONResponse(
        status_code= status.HTTP_200_OK, 
        content = {
            "message": f"course with id: {id} deleted sucessfully!"
        }
    )



                            # CREATE User

@app.post("/users", status_code=status.HTTP_201_CREATED, response_model= UserResponse)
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



@app.get("/users")
def get_users(user: UserModel, db: Session=Depends(get_db)):
    users= db.query(models.User).all()

    return users

@app.get("/db")
def get_db(db: Session = Depends(get_db)):
    return {
        "status": "sql orm alchemy working!"
    }
    

