from fastapi import FastAPI
from .routes import course, users

# from .database import get_db, engine




app= FastAPI()

app.include_router(course.router)
app.include_router(users.router)

# models.Base.metadata.create_all(bind= engine)




@app.get("/")
def home():
    return {
        "message": "Heeello world"
    }




# @app.get("/db")
# def get_db(db: Session = Depends(get_db)):
#     return {
#         "status": "sql orm alchemy working!"
#     }
    

