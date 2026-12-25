from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from llm_client import ask_llm

app = FastAPI()

SYSTEM_PROMPT = "You are a helpful assistant. Answer in a maximum of 3 sentences, in simple English."


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class AskResponse(BaseModel):
    answer: str


@app.get("/")
def home():
    return {"message": "Hello, the API is running"}


@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello, {name}"}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    answer = ask_llm(request.question, system_prompt=SYSTEM_PROMPT)
    if answer is None:
        raise HTTPException(status_code=503, detail="The language model is not available right now.")
    return {"answer": answer}