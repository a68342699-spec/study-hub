"""A small, safe calculator: it only understands math, never runs Python code."""
import ast
import math
import operator

CONSTANTS = {"pi": math.pi, "e": math.e}


def _factorial(n):
    if n != int(n) or not 0 <= n <= 170:
        raise ValueError("Factorial needs a whole number from 0 to 170.")
    return math.factorial(int(n))


def _tan(x):
    if math.isclose(math.cos(math.radians(x)), 0, abs_tol=1e-12):
        raise ValueError("tan is undefined at that angle.")
    return math.tan(math.radians(x))


FUNCTIONS = {
    "sqrt": math.sqrt,
    "abs": abs,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": _tan,
    "log": math.log10,
    "ln": math.log,
    "factorial": _factorial,
}


def _power(a, b):
    if abs(b) > 1000 or abs(a) > 1e100:
        raise ValueError("That power is too big.")
    result = float(a) ** b if abs(b) > 100 else a**b
    if isinstance(result, complex):
        raise ValueError("That has no real-number answer.")
    return result


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: _power,
}


def _evaluate(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.Name) and node.id in CONSTANTS:
        return CONSTANTS[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](_evaluate(node.left), _evaluate(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        value = _evaluate(node.operand)
        return -value if isinstance(node.op, ast.USub) else value
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in FUNCTIONS
        and len(node.args) == 1
        and not node.keywords
    ):
        return FUNCTIONS[node.func.id](_evaluate(node.args[0]))
    raise ValueError("I don't understand that. Try something like 12 * (3 + 4).")


def calculate(text):
    """Return the answer as text, or raise ValueError with a friendly message."""
    if len(text) > 200:
        raise ValueError("That's too long.")
    cleaned = text.lower().strip()
    for old, new in {"^": "**", "×": "*", "÷": "/", "−": "-", "π": "pi", ",": ""}.items():
        cleaned = cleaned.replace(old, new)
    try:
        result = float(_evaluate(ast.parse(cleaned, mode="eval").body))
    except ZeroDivisionError:
        raise ValueError("You can't divide by zero.") from None
    except OverflowError:
        raise ValueError("That number is too big.") from None
    except (SyntaxError, RecursionError, MemoryError):
        raise ValueError("Check your typing. Try something like 12 * (3 + 4).") from None
    except ValueError as error:
        if "math domain" in str(error) or "expected a" in str(error):
            raise ValueError("That has no real-number answer.") from None
        raise
    if not math.isfinite(result):
        raise ValueError("That number is too big.")
    result = round(result, 10)
    if result == int(result) and abs(result) < 1e15:
        return f"{int(result):,}"
    return f"{result:,.10g}"
