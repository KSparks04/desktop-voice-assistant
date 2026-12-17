
from ollama import chat
import json

MODEL_NAME = "llama3.2:3b"

ACTION_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {
            "type": "string",
            "enum": [
                "chat",
                "open_application",
                "battery_status",
                "open_folder",
            ],
        },
        "target": {
            "type": "string",
        },
        "message": {
            "type": "string",
        },
    },
    "required": ["action", "target", "message"],
}


class AIService:
    def _build_messages(self, system_prompt, user_message, conversation_history=None):
        messages = [
            {
                "role": "system",
                "content": system_prompt,
            }
        ]

        # Include the most recent conversation messages.
        if conversation_history:
            for previous_message in conversation_history[-15:]:
                role = previous_message["role"]

                if role not in ("user", "assistant"):
                    continue

                messages.append({
                    "role": role,
                    "content": previous_message["content"],
                })

        # Add the current request last.
        messages.append({
            "role": "user",
            "content": user_message,
        })

        return messages

    def interpret_intent(self, user_message: str,conversation_history=None) -> dict:

        system_prompt = """
                You are the intent interpreter for a desktop voice assistant.

                Determine what the user wants and return the appropriate action.

                Available actions:
                - chat: General questions or conversation.
                - open_application: Open an application such as Spotify or a browser.
                - battery_status: Check the computer's battery.
                - open_folder: Open a folder such as Downloads or Documents.

                Use the conversation history to understand references to previous messages.
                For example, if the user says "open that" and the previous conversation
                clearly identifies an application, use that context.

                For open_application, put the application name in target.
                For open_folder, put the folder name in target.
                For battery_status and chat, use an empty target.

                Keep message short and conversational.
                Do not invent actions.
                """
        response = chat(
            model=MODEL_NAME,
            messages=self._build_messages(
                system_prompt,
                user_message,
                conversation_history
            ),
            format=ACTION_SCHEMA,
            options={"temperature": 0},
        )
        return json.loads(response.message.content)
    
    def stream_response(self, user_message: str,conversation_history=None):
        """Generate a context-aware conversational response."""

        system_prompt = """
You are JARVIS, a helpful desktop voice assistant.

Use the previous conversation messages to understand the user's
questions and references.

Answer clearly and conversationally.
Keep responses reasonably concise because they may be spoken aloud.

You are currently responding conversationally.
Do not return JSON.
Do not claim to have performed desktop actions.
"""

        response = chat(
            model=MODEL_NAME,
            messages=self._build_messages(
                system_prompt,
                user_message,
                conversation_history
            ),
            stream=True,
            options={"temperature": 0.7},
        )

        for chunk in response:
            text = chunk.message.content

            if text:
                yield text

