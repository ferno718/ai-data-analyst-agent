
import requests

from config import OLLAMA_BASE_URL, MODEL_NAME


def ask_model(messages):

    url = f"{OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0.1,
            "num_predict": 350
        }
    }

    response = requests.post(
        url,
        json=payload,
        timeout=(5, 180)
    )

    response.raise_for_status()

    data = response.json()

    return data["message"]["content"]