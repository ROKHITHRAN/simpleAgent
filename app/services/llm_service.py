import requests

from app.config.settings import (
    OLLAMA_BASE_URL,
    MODEL_NAME,
    TEMPERATURE
)

def generate_response(messages):

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": TEMPERATURE
        }
    }

    response = requests.post(
        OLLAMA_BASE_URL,
        json=payload
    )

    response.raise_for_status()

    data = response.json()

    return data["message"]["content"]