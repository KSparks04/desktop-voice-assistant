
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_ai_response(user_input):
    response = client.responses.create(
        model="gpt-6.2-astra",
        instructions="You are a helpful desktop voice assistant. Keep responses concise and conversational.",
        input=user_input
    )

    return response.output_text
