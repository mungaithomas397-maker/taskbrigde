from fastapi import FastAPI
from pydantic import BaseModel
from nova.backend.main import get_system_status, process_message

app = FastAPI(title="NOVA API", version="1.0.0")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return get_system_status()


@app.get("/health")
def health_check():
    return {
        "system": "NOVA",
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    response = process_message(request.message)

    return {
        "system": "NOVA",
        "message": request.message,
        "response": response
    }
