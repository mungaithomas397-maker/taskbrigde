from types import SimpleNamespace

from nova.backend.providers.openai_provider import OpenAIProvider


def test_provider_sends_recent_conversation_history():
    provider = OpenAIProvider.__new__(OpenAIProvider)
    provider.model = "test-model"

    captured = {}

    def fake_create(**kwargs):
        captured.update(kwargs)
        return SimpleNamespace(output_text="NOVA response")

    provider.client = SimpleNamespace(
        responses=SimpleNamespace(create=fake_create)
    )

    history = [
        {"role": "user", "content": f"Message {i}"}
        for i in range(12)
    ]

    result = provider.generate_response("Current message", history)

    assert result == "NOVA response"
    assert captured["input"] == history[-10:] + [
        {"role": "user", "content": "Current message"}
    ]
    assert captured["model"] == "test-model"
