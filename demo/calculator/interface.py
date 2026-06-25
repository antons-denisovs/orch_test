from .operations import add, subtract, multiply, divide

_OPERATORS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def parse_input(raw: str) -> tuple:
    """Parse a string like '3 + 4' into (3.0, '+', 4.0).

    Returns a tuple[float, str, float].
    Raises ValueError on bad format or non-numeric tokens.
    """
    parts = raw.strip().split()
    if len(parts) != 3:
        raise ValueError(
            f"Expected format '<number> <operator> <number>', got: {raw!r}"
        )
    left_str, operator, right_str = parts
    try:
        left = float(left_str)
    except ValueError:
        raise ValueError(f"Invalid number: {left_str!r}")
    try:
        right = float(right_str)
    except ValueError:
        raise ValueError(f"Invalid number: {right_str!r}")
    return left, operator, right


def run_repl() -> None:
    print("Simple Calculator. Type 'quit' or 'exit' to stop.")
    while True:
        try:
            raw = input("Enter expression (e.g. 3 + 4) or 'quit' to exit: ")
        except KeyboardInterrupt:
            print("\nExiting calculator. Goodbye!")
            return

        stripped = raw.strip().lower()
        if stripped in ("quit", "exit"):
            print("Goodbye!")
            return

        try:
            left, operator, right = parse_input(raw)
        except ValueError as exc:
            print(f"Input error: {exc}")
            continue

        if operator not in _OPERATORS:
            print(f"Unknown operator: {operator!r}. Use one of: {', '.join(_OPERATORS)}")
            continue

        try:
            result = _OPERATORS[operator](left, right)
        except ValueError as exc:
            print(f"Error: {exc}")
            continue

        print(f"Result: {result:.10g}")
