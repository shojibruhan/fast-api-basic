from fastapi import FastAPI
from .routes import course, users, auth
from .database import engine
from . import models
from .config import settings


models.Base.metadata.create_all(bind= engine)




app= FastAPI()

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(course.router)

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
    

