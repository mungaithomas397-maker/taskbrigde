"""
NOVA — Network Operations & Virtual Assistant
TASKBRIGDE intelligence foundation.
"""

from datetime import datetime, timezone


def get_system_status():
    """Return NOVA's basic system status."""
    return {
        "system": "NOVA",
        "status": "online",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "message": "NOVA intelligence foundation is ready."
    }


def process_message(message):
    """Process a user's message and generate a basic response."""

    message = message.strip().lower()

    if not message:
        return "Please enter a message."

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! I am NOVA. How can I assist you?"

    if "your name" in message:
        return "My name is NOVA, your TASKBRIGDE virtual assistant."

    if "status" in message:
        return "NOVA is online and ready to assist."

    if "help" in message:
        return "I can respond to messages, provide system status, and assist with basic requests."

    return "I have received your message. I am still learning how to handle this request."


if __name__ == "__main__":
    print(get_system_status())
    print(process_message("Hello NOVA"))
