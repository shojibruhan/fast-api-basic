from fastapi import FastAPI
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


@app.get("/items/{item_id}")
def item(item_id: int, q: str | None = None):
    return {
        "Items" : item_id,
        "q": q
    }

@app.post("/course")
def course_post(test: Course):
    return {
        "test": test
    }