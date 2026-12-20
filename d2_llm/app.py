
from llm_client import ask_ai_stream
from prompts import SYSTEM_PROMPT
from config import MODEL


MAX_HISTORY_MESSAGES = 10


def trim_history(messages):
    """
    Keep the system prompt and the latest complete
    user-assistant conversation pairs.
    """

    while len(messages) > MAX_HISTORY_MESSAGES + 1:
        del messages[1:3]

    return messages


def main():

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    print("=" * 45)
    print("       DATA SCIENCE AI TUTOR")
    print("=" * 45)

    print(f"Model: {MODEL}")
    print("Commands: exit | clear")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if question.lower() == "clear":

            messages = [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                }
            ]

            print("Conversation history cleared.")
            continue

        if not question:
            print("Please enter a question.")
            continue

        messages.append({
            "role": "user",
            "content": question
        })

        try:

            print("\nAI: ", end="", flush=True)

            answer_parts = []

            for chunk in ask_ai_stream(messages):

                print(chunk, end="", flush=True)
                answer_parts.append(chunk)

            print()

            answer = "".join(answer_parts)

            messages.append({
                "role": "assistant",
                "content": answer
            })

            messages = trim_history(messages)

        except RuntimeError as error:

            messages.pop()

            print("\nAPPLICATION ERROR:", error)


if __name__ == "__main__":
    main()