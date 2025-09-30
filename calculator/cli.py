# calculator/cli.py
from .operations import add, subtract, multiply, divide
from typing import Tuple, Union

OPERATIONS = {
    'add': add, '+': add,
    'sub': subtract, 'subtract': subtract, '-': subtract,
    'mul': multiply, 'multiply': multiply, '*': multiply, 'x': multiply,
    'div': divide, 'divide': divide, '/': divide,
}

def to_number(s: str) -> Union[int, float]:
    """Try to parse string to int, then float."""
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            raise ValueError(f"Invalid number: {s!r}")

def parse_and_compute(tokens_or_str) -> Tuple[float, bool]:
    """
    Parse input and compute.
    Returns (result, should_exit).
    If should_exit is True, result is None.
    """
    if isinstance(tokens_or_str, str):
        tokens = tokens_or_str.strip().split()
    else:
        tokens = list(tokens_or_str)

    if not tokens:
        # empty input -> ignore, not an error
        raise ValueError("Empty input")

    cmd = tokens[0].lower()
    if cmd in ('quit', 'exit', 'q'):
        return (None, True)

    if cmd not in OPERATIONS:
        raise ValueError(f"Unknown operation: {cmd}")

    if len(tokens) != 3:
        raise ValueError("Expected format: <operation> <num1> <num2>")

    a = to_number(tokens[1])
    b = to_number(tokens[2])
    func = OPERATIONS[cmd]
    return (func(a, b), False)

def main():
    print("Simple calculator REPL. Examples: 'add 2 3', 'mul 3 4', 'div 5 2'. Type 'quit' to exit.")
    while True:
        try:
            line = input(">>> ").strip()
            if not line:
                continue
            result, should_exit = parse_and_compute(line)
            if should_exit:
                print("Goodbye.")
                break
            print(result)
        except Exception as exc:
            print(f"Error: {exc}")
