from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

# Allow Netlify frontend to make requests to Render backend
app.add_middleware(
            CORSMiddleware,
                allow_origins=["*"],  # ✅ You can replace * with your Netlify URL for stricter security
                    allow_credentials=True,
                        allow_methods=["*"],
                            allow_headers=["*"],
                            )

@app.post("/chat")
async def chat(payload: ChatRequest):
    return {"answer": f"You asked: {payload.question}"}
