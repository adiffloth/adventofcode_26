from collections import deque
from math import isqrt


def parse_graph(lines: list[str]) -> dict[int, set[int]]:
    connections: dict[int, set[int]] = {}

    for line in lines:
        light_text, neighbors_text = line.split("-")
        light = int(light_text)
        for neighbor in map(int, neighbors_text.split(",")):
            connections.setdefault(light, set()).add(neighbor)
            connections.setdefault(neighbor, set()).add(light)

    return connections


def distances_from(
    connections: dict[int, set[int]], start: int
) -> dict[int, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()
        for neighbor in connections[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances


def grid_positions(
    connections: dict[int, set[int]],
) -> dict[int, tuple[int, int]]:
    side_length = isqrt(len(connections))
    if side_length**2 != len(connections):
        raise ValueError("connections do not describe a square grid")

    corners = sorted(
        light for light, neighbors in connections.items() if len(neighbors) == 2
    )
    if len(corners) != 4:
        raise ValueError("connections do not describe a four-corner grid")

    origin = corners[0]
    from_origin = distances_from(connections, origin)
    edge_corner = min(
        (light for light in corners if light != origin),
        key=from_origin.__getitem__,
    )
    from_edge_corner = distances_from(connections, edge_corner)

    positions = {}
    for light, distance in from_origin.items():
        x = (distance - from_edge_corner[light] + side_length - 1) // 2
        positions[light] = (x, distance - x)

    return positions


def transform(
    position: tuple[int, int], side_length: int, orientation: int
) -> tuple[int, int]:
    x, y = position
    last = side_length - 1
    transformations = (
        (x, y),
        (last - y, x),
        (last - x, last - y),
        (y, last - x),
        (last - x, y),
        (x, last - y),
        (y, x),
        (last - y, last - x),
    )
    return transformations[orientation]


def find_light_position(
    lines: list[str],
    light_id: int,
    anchors: dict[int, tuple[int, int]],
) -> tuple[int, int]:
    connections = parse_graph(lines)
    positions = grid_positions(connections)
    side_length = isqrt(len(connections))

    matches = []
    for orientation in range(8):
        transformed_anchors = {
            light: transform(positions[light], side_length, orientation)
            for light in anchors
        }
        first_light = next(iter(anchors))
        offset = (
            anchors[first_light][0] - transformed_anchors[first_light][0],
            anchors[first_light][1] - transformed_anchors[first_light][1],
        )
        if all(
            (
                transformed_anchors[light][0] + offset[0],
                transformed_anchors[light][1] + offset[1],
            )
            == target
            for light, target in anchors.items()
        ):
            target_position = transform(positions[light_id], side_length, orientation)
            matches.append(
                (target_position[0] + offset[0], target_position[1] + offset[1])
            )

    unique_matches = set(matches)
    if len(unique_matches) != 1:
        raise ValueError("anchors do not determine one grid orientation")

    return unique_matches.pop()


lines = open("day_06/0.in").read().splitlines()
anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
print(find_light_position(lines, 2026, anchors))
