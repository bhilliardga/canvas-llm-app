from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

app.add_middleware(
            CORSMiddleware,
                allow_origins=["*"],  # Or use your Netlify domain
                    allow_credentials=True,
                        allow_methods=["*"],
                            allow_headers=["*"],
                            )

class ChatRequest(BaseModel):
        question: str

        @app.post("/chat")
        async def chat(payload: ChatRequest):
                response = openai.ChatCompletion.create(
                                model="gpt-3.5-turbo",
                                        messages=[{"role": "user", "content": payload.question}]
                                            )
                    return {"answer": response["choices"][0]["message"]["content"]}

