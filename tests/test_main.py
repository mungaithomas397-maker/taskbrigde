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

def test_ai_failure_uses_local_knowledge(monkeypatch):
    monkeypatch.setattr(ai_provider, "is_available", lambda: True)

    def simulate_failure(message, history=None):
        raise RuntimeError("AI service unavailable")

    monkeypatch.setattr(ai_provider, "generate_response", simulate_failure)

    result = process_message("What services do you offer")

    assert "Digital Solutions" in result
    assert "Task Assistance" in result
    assert "Customer Support" in result


def test_contact_information():
    result = get_knowledge_response("How can I contact TASKBRIDGE?")
    assert result.startswith("You can contact TASKBRIDGE at ")
