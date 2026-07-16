from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from chatbot import get_response

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials= True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

from typing import List

class Message(BaseModel):
    sender: str
    text: str

from typing import List


class Message(BaseModel):
    sender: str
    text: str


class ChatRequest(BaseModel):
    messages: List[Message]
    
@app.get("/")
def home():
    return {"message": "Healthcare Chatbot API is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    reply = get_response(request.messages)
    
    return {
        "reply" : reply
    }