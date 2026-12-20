
import json

from llm_client import ask_model
from tools import execute_tool
from config import MAX_AGENT_STEPS


SYSTEM_PROMPT = """
You are a tool-using AI agent.

You can use these tools:

1. calculate
   Arguments: {"expression": "85 + 90"}

2. count_words
   Arguments: {"text": "some text here"}

3. get_date
   Arguments: {}

Your job is to understand the user's objective
and decide whether a tool is needed.

Return ONLY a JSON object.

To use a tool:
{
    "action": "calculate",
    "arguments": {
        "expression": "85 + 90"
    }
}

To give the final answer:
{
    "action": "final",
    "answer": "Your response here"
}

Rules:
- Use tools when calculations or word counts are needed.
- Do not invent tool results.
- After receiving a tool result, use it to answer.
- Do not request tools that are not listed.
- If a tool fails, explain the failure.
- Keep the final answer clear and concise.
"""


def run_agent(user_request):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_request
        }
    ]

    for step in range(MAX_AGENT_STEPS):

        print(f"\nAgent step: {step + 1}")

        response = ask_model(messages)

        try:
            decision = json.loads(response)
        except json.JSONDecodeError:
            return "Agent error: Model returned invalid JSON."

        if not isinstance(decision, dict):
            return "Agent error: Invalid decision format."

        action = decision.get("action")

        if action == "final":

            answer = decision.get("answer", "")

            if not isinstance(answer, str):
                return "Agent error: Invalid final answer."

            return answer

        if action not in ("calculate", "count_words", "get_date"):
            return "Agent error: Unknown action."

        arguments = decision.get("arguments", {})

        if not isinstance(arguments, dict):
            return "Agent error: Invalid tool arguments."

        print("Selected tool:", action)

        result = execute_tool(action, arguments)

        print("Tool result:", result)

        # Give the model its previous decision and tool result.
        messages.append({
            "role": "assistant",
            "content": response
        })

        messages.append({
            "role": "user",
            "content": (
                "TOOL RESULT:\n"
                + str(result)
                + "\nNow decide whether to continue "
                  "or provide the final answer."
            )
        })

    return "Agent stopped: Maximum steps reached."


def main():

    print("=" * 50)
    print("MY FIRST TOOL-USING AI AGENT")
    print("=" * 50)

    print("Available tools: calculate, count_words, get_date")
    print("Type 'exit' to stop.\n")

    while True:

        user_request = input("You: ").strip()

        if user_request.lower() == "exit":
            print("Agent stopped.")
            break

        if not user_request:
            continue

        try:

            answer = run_agent(user_request)

            print("\nAI Agent:", answer)
            print("\n" + "-" * 50)

        except Exception as error:

            print("\nAgent error:", error)


if __name__ == "__main__":
    main()