
from ollama_provider import get_ai_response


while True:
    user_message = input("You: ")

    if user_message.lower() == "quit":
        break

    result = get_ai_response(user_message)

    print("AI:", result)
