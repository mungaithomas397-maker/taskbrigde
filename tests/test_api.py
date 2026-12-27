from fastapi.testclient import TestClient
from nova.backend.api import app, conversation_memory
import nova.backend.api as api


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "TASKBRIDGE" in response.text


def test_status_endpoint():
    response = client.get("/status")
    assert response.status_code == 200
    assert response.json()["system"] == "NOVA"


def test_website_assets():
    assert client.get("/style.css").status_code == 200
    assert client.get("/script.js").status_code == 200


def test_chat_endpoint(monkeypatch):
    monkeypatch.setattr(
        api,
        "process_message",
        lambda message, history: "Hello from NOVA"
    )

    response = client.post(
        "/chat",
        json={"message": "Hello"}
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Hello from NOVA"
    assert response.json()["conversation_id"]


def test_conversation_continuity(monkeypatch):
    conversation_id = "test-api-continuity"
    conversation_memory.clear_history(conversation_id)
    received = []

    def fake_process(message, history):
        received.append(list(history))
        return "Response received"

    monkeypatch.setattr(api, "process_message", fake_process)

    try:
        client.post(
            "/chat",
            json={
                "message": "Hello",
                "conversation_id": conversation_id
            }
        )

        client.post(
            "/chat",
            json={
                "message": "Tell me more",
                "conversation_id": conversation_id
            }
        )

        assert len(received) == 2
        assert len(received[1]) == 2
        assert received[1][0]["content"] == "Hello"
    finally:
        conversation_memory.clear_history(conversation_id)


def test_chat_rejects_missing_message():
    response = client.post("/chat", json={})
    assert response.status_code == 422


def test_chat_rejects_non_string_message():
    response = client.post("/chat", json={"message": 123})
    assert response.status_code == 422


def test_chat_rejects_overlong_message():
    response = client.post("/chat", json={"message": "A" * 2001})
    assert response.status_code == 422


def test_chat_handles_processing_error(monkeypatch, caplog):
    def fail_processing(message, history):
        raise RuntimeError("Internal database details")
    monkeypatch.setattr(api, "process_message", fail_processing)
    response = client.post("/chat", json={"message": "Hello"})
    assert response.status_code == 500
    assert "Internal database details" not in response.text
    assert "NOVA message processing failed" in caplog.text


def test_cors_allows_taskbridge_origin():
    response = client.options("/chat", headers={"Origin": "https://crispy-fishstick-6vxg955p4rpvcr5qj-5500.app.github.dev", "Access-Control-Request-Method": "POST"})
    assert response.headers.get("access-control-allow-origin") == "https://crispy-fishstick-6vxg955p4rpvcr5qj-5500.app.github.dev"


def test_cors_rejects_unknown_origin():
    response = client.options("/chat", headers={"Origin": "https://example.com", "Access-Control-Request-Method": "POST"})
    assert "access-control-allow-origin" not in response.headers
def test_chat_rate_limit(monkeypatch):
    api._request_times.clear()
    monkeypatch.setattr(api, "RATE_LIMIT", 5)
    monkeypatch.setattr(api, "process_message", lambda message, history: "NOVA response")

    for i in range(5):
        response = client.post("/chat", json={"message": f"Message {i}"})
        assert response.status_code == 200

    response = client.post("/chat", json={"message": "One more message"})
    assert response.status_code == 429
    api._request_times.clear()


def test_chat_rejects_overlong_conversation_id():
    response = client.post("/chat", json={"message": "Hello", "conversation_id": "A" * 101})
    assert response.status_code == 422
