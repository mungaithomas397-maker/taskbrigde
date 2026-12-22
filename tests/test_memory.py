from nova.backend.memory.conversation_memory import ConversationMemory


def test_save_message():
    memory = ConversationMemory()
    memory.add_message("user1", "user", "Hello NOVA")
    assert len(memory.get_history("user1")) == 1


def test_separate_conversations():
    memory = ConversationMemory()
    memory.add_message("user1", "user", "Hello")
    memory.add_message("user2", "user", "Good morning")

    assert len(memory.get_history("user1")) == 1
    assert len(memory.get_history("user2")) == 1
    assert memory.get_history("user1")[0]["content"] == "Hello"


def test_message_limit():
    memory = ConversationMemory(max_messages=2)

    memory.add_message("user1", "user", "First")
    memory.add_message("user1", "user", "Second")
    memory.add_message("user1", "user", "Third")

    history = memory.get_history("user1")

    assert len(history) == 2
    assert history[0]["content"] == "Second"
    assert history[1]["content"] == "Third"


def test_clear_history():
    memory = ConversationMemory()
    memory.add_message("user1", "user", "Hello")
    memory.clear_history("user1")

    assert memory.get_history("user1") == []
