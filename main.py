from fastapi import FastAPI, HTTPException, status, Response
from fastapi.responses import JSONResponse
from schema import Course
import psycopg2
from psycopg2.extras import RealDictCursor
import time
app= FastAPI()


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

@app.get("/items")
def items():
    cursor.execute(""" select * from course """)
    data= cursor.fetchall()
    return {
        "Courses": data
    }

@app.post("/items")
def create_post(post: Course):
    cursor.execute(""" INSERT INTO 
                   course(name, instructor, duration, website) 
                   VALUES(%s, %s, %s, %s) RETURNING * """, 
                   (post.name, post.instructor, post.duration, str(post.website)))
    new_post = cursor.fetchone()
    conn.commit()
    return {
        "message": "Saved Successfully!",
        "Courses": new_post
    }


@app.get("/items/{id}")
def get_single_course(id: int):
    cursor.execute(""" SELECT * FROM course WHERE id = %s """, (str(id),))
    item= cursor.fetchone()
    if not item:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = f"Course with id {id} was not found!" 
        )
    return {
        "Course Item" : item
    }

@app.delete("/items/{id}")
def delete_course(id: int):
    cursor.execute("""
    DELETE FROM course WHERE id=%s returning *
 """, ((str(id),)))
    deleted_course= cursor.fetchone()
    conn.commit()

    if delete_course == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = f"Course with id {id} was not found!"
            )
    # return Response(status_code=status.HTTP_404_NOT_FOUND)
    return JSONResponse(status_code= status.HTTP_404_NOT_FOUND, content={
        "message": f"course with id: {id} deleted sucessfully!"
    })


@app.put("/items/{id}")
def update_course(id: int, course: Course):
    cursor.execute("""UPDATE course SET
                   name=%s, instructor=%s, duration=%s, website=%s WHERE id= %s RETURNING *
                   """,
                   (course.name, course.instructor, course.duration, str(course.website), str(id))
                   )
    update_course= cursor.fetchone()
    conn.commit()

    if update_course == None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = f"Course with id {id} was not found!"
        )
    return {
        "updated course": update_course
    }

@app.post("/course")
def course_post(test: Course):
    return {
        "test": test
    }