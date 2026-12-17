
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

def get_ai_response(user_message: str) -> dict:
    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": """
You are the intent interpreter for a desktop voice assistant.

Determine what the user wants and return the appropriate action.

Available actions:
- chat: General questions or conversation.
- open_application: Open an application such as Spotify or a browser.
- battery_status: Check the computer's battery.
- open_folder: Open a folder such as Downloads or Documents.

For open_application, put the application name in target.
For open_folder, put the folder name in target.
For battery_status and chat, use an empty target.

Keep message short and conversational.
Do not invent actions.
""",
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        format=ACTION_SCHEMA,
        options={"temperature": 0},
    )

    result = json.loads(response.message.content)

    return result