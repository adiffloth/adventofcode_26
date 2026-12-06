def press(value: int, button: str) -> int:
    operation = button[1:-1]

    if operation == "bksp":
        return int(str(value)[:-1] or 0)
    if operation == "oct":
        return int(format(value, "o"))
    if operation.startswith("*"):
        return value * int(operation[1:])
    if operation.startswith("/"):
        return value // int(operation[1:])
    if "->" in operation:
        old, new = operation.split("->")
        return int(str(value).replace(old, new))

    return int(f"{value if value else ''}{operation}")


def solve(input_text: str) -> int:
    buttons = input_text.split()
    reachable = {0}
    current = {0}

    for _ in range(3):
        current = {press(value, button) for value in current for button in buttons}
        reachable.update(current)

    return sum(reachable)

if __name__ == "__main__":
    print(solve(open('day_05/0.in').read()))
