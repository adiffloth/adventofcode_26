from fractions import Fraction


def parse_at(instruction):
    loc, coord = instruction.split(" is at ")
    coord = tuple(int(x) for x in coord.split(","))
    return loc, coord


def parse_from(instruction):
    loc, c_d = instruction.split(" is ")
    delta, dest = c_d.split(" from ")
    delta = tuple(int(x) for x in delta.split(","))
    return loc, delta, dest


def parse_between(instruction):
    loc, x_y = instruction.split(" is between ")
    x, y = x_y.split(" and ")
    return loc, x, y


def solve(lines, target):
    # Each row represents a linear equation for both coordinate components.
    equations = []
    for line in lines:
        if " is at " in line:
            loc, coord = parse_at(line)
            terms = [(loc, 1)]
        elif " from " in line:
            loc, coord, dest = parse_from(line)
            terms = [(loc, 1), (dest, -1)]
        elif " is between " in line:
            loc, x, y = parse_between(line)
            terms = [(loc, 2), (x, -1), (y, -1)]
            coord = (0, 0)
        else:
            raise ValueError(f"Unrecognized line format: {line}")

        row = {}
        for name, coefficient in terms:
            row[name] = row.get(name, 0) + coefficient
        equations.append(
            (
                {name: Fraction(value) for name, value in row.items() if value},
                tuple(Fraction(value) for value in coord),
            )
        )

    # Sparse Gaussian elimination, using the same coefficients for x and y.
    pivots = {}
    for row, coord in equations:
        coord = list(coord)
        while row:
            pivot = min(row)
            if pivot not in pivots:
                factor = row[pivot]
                row = {name: value / factor for name, value in row.items()}
                coord = [value / factor for value in coord]
                pivots[pivot] = (row, coord)
                break
            factor = row[pivot]
            other, other_coord = pivots[pivot]
            for name, value in other.items():
                row[name] = row.get(name, 0) - factor * value
                if not row[name]:
                    del row[name]
            coord = [
                value - factor * other_value
                for value, other_value in zip(coord, other_coord)
            ]
        else:
            if any(coord):
                raise ValueError("The location instructions are inconsistent")

    # Substitute only the variables needed to determine the target.
    remaining = {target: Fraction(1)}
    result = [Fraction(0), Fraction(0)]
    while remaining:
        name = min(remaining)
        factor = remaining.pop(name)
        if name not in pivots:
            raise ValueError(
                f"{target} is not uniquely determined (free variable: {name})"
            )
        row, coord = pivots[name]
        result = [value + factor * other for value, other in zip(result, coord)]
        for other, value in row.items():
            if other != name:
                remaining[other] = remaining.get(other, 0) - factor * value
                if not remaining[other]:
                    del remaining[other]
    return tuple(result)

if __name__ == "__main__":
    lines = open("day_07/0.in").read().splitlines()
    coord = solve(lines, "X")
    print(f"{coord[0]},{coord[1]}")