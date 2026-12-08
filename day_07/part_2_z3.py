from z3 import Real, Solver, Or, sat, unsat
from part_2 import parse_at, parse_from, parse_between


def solve(lines, target):
    solver = Solver()
    locations = {}

    def location(name):
        if name not in locations:
            locations[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
        return locations[name]

    for line in lines:
        if " is at " in line:
            loc, coord = parse_at(line)
            x, y = location(loc)
            solver.add(x == coord[0], y == coord[1])

        elif " from " in line:
            loc, delta, dest = parse_from(line)
            x, y = location(loc)
            dest_x, dest_y = location(dest)
            solver.add(x == dest_x + delta[0], y == dest_y + delta[1])

        elif " is between " in line:
            loc, first, second = parse_between(line)
            x, y = location(loc)
            first_x, first_y = location(first)
            second_x, second_y = location(second)
            solver.add(2 * x == first_x + second_x)
            solver.add(2 * y == first_y + second_y)

        else:
            raise ValueError(f"Unrecognized line format: {line}")

    target_x, target_y = location(target)

    if solver.check() != sat:
        raise ValueError("The location instructions are inconsistent")

    model = solver.model()
    x = model.eval(target_x, model_completion=True)
    y = model.eval(target_y, model_completion=True)

    # Ask whether another solution can give the target different coordinates.
    solver.add(Or(target_x != x, target_y != y))
    result = solver.check()
    if result == sat:
        raise ValueError(f"{target} is not uniquely determined")
    if result != unsat:
        raise ValueError(f"Could not determine whether {target} is unique: {result}")

    return x, y


if __name__ == "__main__":
    lines = open("day_07/0.in").read().splitlines()
    x, y = solve(lines, "X")
    print(f"{x},{y}")
