
import json
import requests

from config import (
    MODEL,
    OLLAMA_URL,
    TIMEOUT,
    TEMPERATURE,
    MAX_OUTPUT_TOKENS
)


def ask_ai_stream(messages):

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": True,
        "options": {
            "temperature": TEMPERATURE,
            "num_predict": MAX_OUTPUT_TOKENS
        }
    }

    try:

        with requests.post(
            OLLAMA_URL,
            json=payload,
            stream=True,
            timeout=(5, TIMEOUT)
        ) as response:

            response.raise_for_status()

            for line in response.iter_lines():

                if not line:
                    continue

                data = json.loads(line.decode("utf-8"))

                chunk = data.get("message", {}).get("content", "")

                if chunk:
                    yield chunk

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "Cannot connect to Ollama. Check whether it is running."
        ) from error

    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "The model took too long to respond."
        ) from error

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            f"Ollama returned an HTTP error: {error}"
        ) from error

    except (ValueError, KeyError, TypeError, UnicodeDecodeError) as error:
        raise RuntimeError(
            "Ollama returned an unexpected response."
        ) from error