from fastapi import FastAPI
from fastapi import APIRouter


router = APIRouter(
    prefix="/diary",
    tags=["Diary"]
)

@router.get("/")
async def get_diary():
    return {"message": "AI diary generated!"}