# main.py
from fastapi import FastAPI
from database import engine
import model
from router import router

model.Base.metadata.create_all(bind=engine)

app = FastAPI()
@app.get("/")
def home():
    return {"message": "API is working 🚀"}

app.include_router(router)