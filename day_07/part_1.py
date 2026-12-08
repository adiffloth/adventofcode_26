from collections import deque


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


def create_dict(lines):
    d = {}
    deferred = 0
    total_deferred = 0
    orig_len = len(lines)
    while lines:
        line = lines.popleft()
        if " is at " in line:
            loc, coord = parse_at(line)
            d[loc] = coord
            deferred = 0
        elif " from " in line:
            loc, delta, dest = parse_from(line)
            if dest in d:
                d[loc] = (d[dest][0] + delta[0], d[dest][1] + delta[1])
                deferred = 0
            else:
                lines.append(line)
                deferred += 1
                total_deferred += 1
        elif " is between " in line:
            loc, x, y = parse_between(line)
            if x in d and y in d:
                d[loc] = (int((d[x][0] + d[y][0]) / 2), int((d[x][1] + d[y][1]) / 2))
                deferred = 0
            else:
                lines.append(line)
                deferred += 1
                total_deferred += 1
        else:
            raise ValueError(f"Unrecognized line format: {line}")
        if lines and deferred == len(lines):
            print("Resolved all resolvable lines.")
            print(f"Resolved: {orig_len - len(lines)}")
            print(f"Unresolvable: {len(lines)}")
            break

    print(f"Total deferrals: {total_deferred}")
    return d


if __name__ == "__main__":
    lines = deque(open("day_07/0.in").read().splitlines())
    d = create_dict(lines)

    try:
        print(f"{d['SHOVEL'][0]},{d['SHOVEL'][1]}")
    except KeyError:
        print("SHOVEL not found")

    try:
        print(f"{d['X'][0]},{d['X'][1]}")
    except KeyError:
        print("X not found")
