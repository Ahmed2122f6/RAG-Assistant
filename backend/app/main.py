from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.services.rag_chain import ask_question


app = FastAPI(
    title="TechZone RAG Assistant"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "TechZone RAG Assistant is running."
    }


@app.post("/ask")
def ask(data: Question):

    answer = ask_question(data.question)

    return {
        "question": data.question,
        "answer": answer
    }