
import requests

MODEL = "qwen2.5:1.5b"
URL = "http://localhost:11434/api/chat"

# Keep the system instructions throughout the session.
messages = [
    {
        "role": "system",
        "content": """
        You are an AI-powered customer feedback classification system.

        Analyse the feedback provided by the user.

        Return a JSON object containing:
        - category
        - sentiment
        - priority
        - explanation

        Use only the information provided.
        Do not invent customer details.
        Keep the explanation short.
        """
    }
]


def ask_ai(question):

    # Add the user's message to the conversation.
    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.2,
            "num_predict": 180
        }
    }

    try:
        response = requests.post(
            URL,
            json=payload,
            timeout=(5, 180)
        )

        # Raise an error for unsuccessful HTTP responses.
        response.raise_for_status()

        # Convert JSON into a Python dictionary.
        result = response.json()

        # Extract the model's response.
        answer = result["message"]["content"]

        # Save the assistant's response.
        messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except requests.exceptions.ConnectionError:
        messages.pop()
        return "ERROR: Cannot connect to Ollama. Check whether Ollama is running."

    except requests.exceptions.Timeout:
        messages.pop()
        return "ERROR: The model took too long to respond. Try a shorter question."

    except requests.exceptions.HTTPError as error:
        messages.pop()
        return f"HTTP ERROR: {error}"

    except (ValueError, KeyError):
        messages.pop()
        return "ERROR: Received an unexpected response from Ollama."


print("=== DATA SCIENCE AI TUTOR ===")
print("Type 'exit' to close the application.")
print("Type 'clear' to start a fresh conversation.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Goodbye!")
        break

    if question.lower() == "clear":
        messages = messages[:1]
        print("Conversation history cleared.")
        continue

    if not question:
        print("Please enter a question.")
        continue

    answer = ask_ai(question)

    print("\nAI:", answer)