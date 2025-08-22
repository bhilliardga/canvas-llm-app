from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
async def chat(payload: ChatRequest):
    return {"answer": f"You asked: {payload.question}"}
