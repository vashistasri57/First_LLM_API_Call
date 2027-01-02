
from prompts import SYSTEM_PROMPT


class Conversation:

    def __init__(self):
        # Start conversation with system prompt
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    def add_message(self, role, content):
        # Add a new message
        self.messages.append({
            "role": role,
            "content": content
        })

        # Keep system prompt and last 10 messages
        if len(self.messages) > 11:
            self.messages = [
                self.messages[0]
            ] + self.messages[-10:]

    def get_messages(self):
        return self.messages
