from uuid import uuid4
from nova.backend.memory.conversation_memory import conversation_memory
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from nova.backend.main import get_system_status, process_message

app = FastAPI(title="NOVA API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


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
    conversation_id = request.conversation_id or str(uuid4())

    history = conversation_memory.get_history(conversation_id)

    response = process_message(request.message, history)

    conversation_memory.add_message(
        conversation_id, "user", request.message
    )

    conversation_memory.add_message(
        conversation_id, "assistant", response
    )

    return {
        "system": "NOVA",
        "conversation_id": conversation_id,
        "message": request.message,
        "response": response
    }
