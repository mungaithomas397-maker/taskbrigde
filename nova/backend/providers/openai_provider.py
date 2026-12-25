import os
from openai import OpenAI
from nova.backend.knowledge import TASKBRIDGE_KNOWLEDGE


class OpenAIProvider:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

        self.client = (
            OpenAI(api_key=self.api_key, timeout=30.0, max_retries=2)
            if self.api_key
            else None
        )

    def is_available(self):
        return self.client is not None

    def generate_response(self, message):
        if not self.client:
            return None

        response = self.client.responses.create(
            model=self.model,
            instructions=(
                "You are NOVA, the intelligent virtual assistant "
                "of TASKBRIDGE. Be helpful, professional, clear, "
                "and honest. Use the official TASKBRIDGE information "
                "below. Never invent services, prices, policies, "
                "or contact details.\n\n"
                + TASKBRIDGE_KNOWLEDGE
            ),
            input=message
        )

        return response.output_text
