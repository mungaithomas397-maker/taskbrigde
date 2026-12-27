import logging
from uuid import uuid4
from collections import defaultdict, deque
from time import monotonic
from nova.backend.memory.conversation_memory import conversation_memory
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
from pathlib import Path
from fastapi.responses import FileResponse
from nova.backend.main import get_system_status, process_message

logger = logging.getLogger(__name__)

app = FastAPI(title="NOVA API", version="1.0.0")

PROJECT_ROOT = Path(__file__).resolve().parents[2]


@app.get("/", include_in_schema=False)
def website_home():
    return FileResponse(PROJECT_ROOT / "index.html")


@app.get("/style.css", include_in_schema=False)
def website_css():
    return FileResponse(PROJECT_ROOT / "style.css", media_type="text/css")


@app.get("/script.js", include_in_schema=False)
def website_javascript():
    return FileResponse(PROJECT_ROOT / "script.js", media_type="application/javascript")

RATE_LIMIT = 5
RATE_WINDOW = 60
_request_times = defaultdict(deque)

def check_rate_limit(client_ip):
    now = monotonic()
    timestamps = _request_times[client_ip]
    while timestamps and now - timestamps[0] >= RATE_WINDOW:
        timestamps.popleft()
    if len(timestamps) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Too many requests. Please try again later.")
    timestamps.append(now)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://crispy-fishstick-6vxg955p4rpvcr5qj-5500.app.github.dev"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str = Field(..., max_length=2000)
    conversation_id: Optional[str] = Field(default=None, max_length=100)


@app.get("/status")
def home():
    return get_system_status()


@app.get("/health")
def health_check():
    return {
        "system": "NOVA",
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest, http_request: Request):
    client_ip = http_request.client.host if http_request.client else "unknown"
    check_rate_limit(client_ip)
    conversation_id = request.conversation_id or str(uuid4())

    history = conversation_memory.get_history(conversation_id)

    try:
        response = process_message(request.message, history)
    except Exception:
        logger.exception("NOVA message processing failed")
        raise HTTPException(status_code=500, detail="NOVA could not process your request. Please try again.")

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
