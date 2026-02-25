from fastapi import FastAPI
from app.routers import diary

app = FastAPI(title="AI_Diary_generater - Step1")

app.include_router(diary.router)

@app.get("/")
def read_root():
    return{"Hello": "Wprld"}