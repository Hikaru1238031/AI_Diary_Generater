from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class Memo(BaseModel):
    memo: str

class DiaryResponse(BaseModel):
    title: str
    content: str
    mood: str

@app.get("/generate")
async def get_memo(request: Memo):
    
    content = request.memo.strip() #空白削除の関数
    
    print(f"届いたメモ:{request.memo}")
    is_success = False
    if len(request.memo) > 0:
        is_success = True
    if is_success:
        print(f"受け取りました")
        return {"status": "success", "message": "受け取りました"}
    else:
        print(f"文章を入力してください")
        return {"status": "error", "message": "文章を入力してください"}        

@app.post("/generate")
async def send_back_diary(request: Memo):
    return #完成したらAI_diaryを送る

