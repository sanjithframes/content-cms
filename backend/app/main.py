from fastapi import FastAPI

from app.db.database import Base, engine
from app.models import Content


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="ContentOS API"
)


@app.get("/")
def root():
    return {
        "message": "ContentOS API Running"
    }