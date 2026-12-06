from part_1 import press


def solve(input_text: str) -> int:
    buttons = input_text.split()
    reachable = {0}
    pending = [0]

    while pending:
        value = pending.pop()

        for button in buttons:
            next_value = press(value, button)
            if next_value > 9999:
                next_value = value

            if next_value not in reachable:
                reachable.add(next_value)
                pending.append(next_value)

    return sum(reachable)


print(solve(open("day_05/0.in").read()))
