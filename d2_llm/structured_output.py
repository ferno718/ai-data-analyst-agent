
import json
import requests
from schemas import FeedbackResult
from config import MODEL, OLLAMA_URL, TIMEOUT


def classify_feedback(feedback):

    messages = [
        {
            "role": "system",
            "content": """
            You are a customer feedback classification system.

            Return valid JSON containing:
            sentiment: positive, negative, or mixed
            category: delivery, product, service, or other
            explanation: a short explanation

            Do not add markdown or extra text.
            """
        },
        {
            "role": "user",
            "content": feedback
        }
    ]

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=(5, TIMEOUT)
        )

        response.raise_for_status()

        result = response.json()

        answer = result["message"]["content"]

        parsed_answer = json.loads(answer)

        validated_answer = FeedbackResult.model_validate(
            parsed_answer
        )

        return validated_answer.model_dump()

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Ollama communication failed: {error}"
        ) from error

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError(
            "The model returned invalid or unexpected JSON."
        ) from error


if __name__ == "__main__":

    feedback = input("Enter customer feedback: ")

    try:

        result = classify_feedback(feedback)

        print("\nSTRUCTURED RESULT:")

        print(json.dumps(
            result,
            indent=4
        ))

        print("\nSentiment:", result["sentiment"])
        print("Category:", result["category"])

    except RuntimeError as error:
        print("ERROR:", error)