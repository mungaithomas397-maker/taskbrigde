from copy import deepcopy


class ConversationMemory:
    def __init__(self, max_messages=20):
        self.conversations = {}
        self.max_messages = max_messages

    def add_message(self, conversation_id, role, content):
        history = self.conversations.setdefault(conversation_id, [])
        history.append({
            "role": role,
            "content": content
        })
        self.conversations[conversation_id] = history[-self.max_messages:]

    def get_history(self, conversation_id):
        return deepcopy(self.conversations.get(conversation_id, []))

    def clear_history(self, conversation_id):
        self.conversations.pop(conversation_id, None)


conversation_memory = ConversationMemory()
