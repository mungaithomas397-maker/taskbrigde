"""
NOVA — Network Operations & Virtual Assistant
TASKBRIDGE AI foundation.
"""

from datetime import datetime, timezone

from dotenv import load_dotenv

from nova.backend.providers.openai_provider import OpenAIProvider
from nova.backend.knowledge import TASKBRIDGE_KNOWLEDGE

load_dotenv()

ai_provider = OpenAIProvider()


def get_system_status():
    """Return NOVA's system status."""
    return {
        "system": "NOVA",
        "status": "online",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "message": "NOVA intelligence foundation is ready.",
        "ai_enabled": ai_provider.is_available()
    }


def get_knowledge_response(message, history=None):
    text = message.lower()
    history = history or []

    previous = " ".join(
        item["content"].lower()
        for item in history
        if item["role"] == "assistant"
    )

    if "taskbridge offers:" in previous:
        services = {
            "first": (
                "Digital Solutions provides accessible digital "
                "assistance designed around customer needs."
            ),
            "second": (
                "Task Assistance helps customers identify and "
                "connect with solutions for their everyday tasks."
            ),
            "third": (
                "Customer Support focuses on communication, "
                "reliability, and a positive customer experience."
            )
        }

        if any(term in text for term in [
            "first one", "first service", "number one"
        ]):
            return services["first"]

        if any(term in text for term in [
            "second one", "second service", "number two"
        ]):
            return services["second"]

        if any(term in text for term in [
            "third one", "third service", "number three",
            "last one", "last service"
        ]):
            return services["third"]


    if any(word in text for word in ["service", "services", "offer"]):
        return "TASKBRIDGE offers: 1. Digital Solutions — accessible digital assistance. 2. Task Assistance — help with everyday tasks. 3. Customer Support — communication and customer assistance."

    if any(word in text for word in ["mission", "purpose", "goal"]):
        return "TASKBRIDGE's mission is to make accessing digital services simpler, more convenient, and more efficient."

    if any(word in text for word in ["contact", "email", "reach"]):
        for line in TASKBRIDGE_KNOWLEDGE.splitlines():
            if "Email:" in line:
                return "You can contact TASKBRIDGE at " + line.split("Email:", 1)[1].strip()

    if "digital solutions" in text:
        return "Digital Solutions provides accessible digital assistance designed around customer needs."

    if "task assistance" in text:
        return "Task Assistance helps customers identify and connect with solutions for everyday tasks."

    if "customer support" in text:
        return "TASKBRIDGE Customer Support focuses on communication, reliability, and a positive customer experience."

    if any(phrase in text for phrase in [
        "give me an example", "tell me more",
        "explain further", "how does that help",
        "can you explain"
    ]):
        if "task assistance" in previous:
            return (
                "Task Assistance helps customers identify "
                "solutions for everyday tasks. For example, "
                "NOVA can explain TASKBRIDGE services and "
                "guide customers towards relevant assistance."
            )

        if "digital solutions" in previous:
            return (
                "Digital Solutions provides accessible digital "
                "assistance designed around customer needs."
            )

        if "customer support" in previous:
            return (
                "Customer Support focuses on clear communication "
                "and a positive customer experience."
            )

    return None


def process_message(message, history=None):
    """Process messages using AI or the basic fallback."""

    message = message.strip()

    if not message:
        return "Please enter a message."

    ai_error = False

    if ai_provider.is_available():
        try:
            response = ai_provider.generate_response(message)
            if response:
                return response
            ai_error = True
        except Exception:
            ai_error = True

    knowledge_response = get_knowledge_response(message, history)
    if knowledge_response:
        return knowledge_response

    lower_message = message.lower()

    if any(word in lower_message for word in ["hello", "hi", "hey"]):
        return "Hello! I am NOVA. How can I assist you?"

    if "your name" in lower_message:
        return "My name is NOVA, your TASKBRIDGE virtual assistant."

    if "status" in lower_message:
        return "NOVA is online and ready to assist."

    if "help" in lower_message:
        return (
            "I can respond to messages, provide system status, "
            "and assist with basic TASKBRIDGE requests."
        )

    if ai_error:
        return (
            "I'm having trouble connecting to my AI service "
            "right now. Please try again shortly."
        )

    return (
        "I have received your message. "
        "My advanced AI capabilities are not yet configured."
    )


if __name__ == "__main__":
    print(get_system_status())
    print(process_message("Hello NOVA"))
