
import ast
import operator
from datetime import date


# Only allow basic arithmetic operations.
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):

    if len(expression) > 100:
        raise ValueError("Expression is too long.")

    tree = ast.parse(expression, mode="eval")

    def evaluate(node):

        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Only numbers are allowed.")

        if isinstance(node, ast.BinOp):
            operation = OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Exponent is too large.")

            return operation(left, right)

        if isinstance(node, ast.UnaryOp):
            operation = OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            return operation(evaluate(node.operand))

        raise ValueError("Invalid mathematical expression.")

    result = evaluate(tree)

    if isinstance(result, (int, float)):
        if abs(result) > 1e100:
            raise ValueError("Result is too large.")

    return result


def count_words(text):

    words = text.split()

    return len(words)


def get_date():

    return date.today().isoformat()


# Tool registry
TOOLS = {
    "calculate": calculate,
    "count_words": count_words,
    "get_date": get_date
}


def execute_tool(tool_name, arguments):

    if tool_name not in TOOLS:
        return "Error: Tool does not exist."

    try:

        if tool_name == "calculate":
            return str(calculate(arguments["expression"]))

        if tool_name == "count_words":
            return str(count_words(arguments["text"]))

        if tool_name == "get_date":
            return str(get_date())

    except (ValueError, TypeError, KeyError, ZeroDivisionError) as error:
        return f"Tool error: {error}"

    return "Error: Tool execution failed."