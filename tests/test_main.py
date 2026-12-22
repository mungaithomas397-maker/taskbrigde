from nova.backend.main import (
    ai_provider,
    get_knowledge_response,
    process_message,
)


def test_services_information():
    result = get_knowledge_response("What services do you offer")
    assert "Digital Solutions" in result
    assert "Task Assistance" in result
    assert "Customer Support" in result


def test_mission_information():
    result = get_knowledge_response("What is your mission")
    assert "simpler" in result


def test_service_followup():
    history = [
        {
            "role": "assistant",
            "content": "TASKBRIDGE offers: 1. Digital Solutions. 2. Task Assistance. 3. Customer Support."
        }
    ]
    result = get_knowledge_response("Tell me about the second one", history)
    assert "Task Assistance" in result


def test_empty_message(monkeypatch):
    monkeypatch.setattr(ai_provider, "is_available", lambda: False)
    assert process_message("   ") == "Please enter a message."


def test_greeting(monkeypatch):
    monkeypatch.setattr(ai_provider, "is_available", lambda: False)
    assert "Hello" in process_message("Hello NOVA")
