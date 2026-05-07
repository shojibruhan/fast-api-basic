from fastapi import  HTTPException, status,  Depends, APIRouter
from fastapi.responses import JSONResponse
from ..oauth2 import current_user
from .. import models
from sqlalchemy.orm import Session
from ..database import get_db, engine
from ..schema import Course, CourseResponse
from typing import List
from ..utils import hash_password



router= APIRouter(
    prefix="/courses",
    tags=['courses']
)

    

# POST a item (CREATE)

# @router.post("/items")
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


@router.post("/", response_model=CourseResponse)
def course_course(course: Course, db: Session = Depends(get_db),  current_user:models.User = Depends(current_user)):
    # new_course= models.Course(
    #     name= course.name,
    #     instructor= course.instructor,
    #     duration= course.duration,
    #     website= str(course.website)
    # )
    new_course= models.Course(**course.model_dump(), creator_id= current_user.id)
    new_course.website= str(course.website)
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course



# GET all items (READ)

# @router.get("/items")
# def items():
#     cursor.execute(""" select * from course """)
#     data= cursor.fetchall()
#     return {
#         "Courses": data
#     }

# @router.get("/courses")
@router.get("/", response_model=List[CourseResponse])
def get_all_courses(db: Session= Depends(get_db), current_user:models.User= Depends(current_user)):
    courses= db.query(models.Course).all()

    return courses

@router.get("/me", response_model= List[CourseResponse])
def get_my_courses(db: Session= Depends(get_db), current_user: models.User= Depends(current_user)):
    courses= db.query(models.Course).filter(models.Course.creator_id == current_user.id).all()

    return courses



# GET a single item

# @router.get("/items/{id}")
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

@router.get("/{id}", response_model= CourseResponse)
def get_single_course(id: int, db: Session= Depends(get_db)):
    course= db.query(models.Course).filter(models.Course.id == id).first()

    if not course:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = f"Course with id {id} was not found!"
        )
    return course


# Update an item (UPDATE an item)

# @router.put("/items/{id}")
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

@router.put("/{id}", response_model= CourseResponse)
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


# @router.delete("/items/{id}")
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

@router.delete("/{id}")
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

