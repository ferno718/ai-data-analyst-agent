import requests

from config import OLLAMA_BASE_URL, EMBEDDING_MODEL


def create_embeddings(texts):

    url = f"{OLLAMA_BASE_URL}/api/embed"

    payload = {
        "model": EMBEDDING_MODEL,
        "input": texts
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=(5, 180)
        )

        response.raise_for_status()

        data = response.json()

        return data["embeddings"]

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Embedding request failed: {error}"
        ) from error

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError(
            "Unexpected embedding response from Ollama."
        ) from error