from collections import deque

import networkx as nx


def find_middle(lines: list[str]) -> int:
    connections: dict[int, set[int]] = {}

    for line in lines:
        light_text, neighbors_text = line.split("-")
        light = int(light_text)

        for neighbor in map(int, neighbors_text.split(",")):
            connections.setdefault(light, set()).add(neighbor)
            connections.setdefault(neighbor, set()).add(light)

    remaining = set(connections)
    connection_counts = {
        light: len(neighbors) for light, neighbors in connections.items()
    }
    outer_lights = deque(
        light for light, count in connection_counts.items() if count < 4
    )

    while len(remaining) > 1:
        if not outer_lights:
            raise ValueError("connections do not describe an odd square grid")

        light = outer_lights.popleft()
        remaining.remove(light)
        for neighbor in connections[light]:
            if neighbor in remaining:
                connection_counts[neighbor] -= 1
                if connection_counts[neighbor] == 3:
                    outer_lights.append(neighbor)

    return next(iter(remaining))


def find_middle_networkx(lines: list[str]) -> int:
    graph = nx.Graph()

    for line in lines:
        light_text, neighbors_text = line.split("-")
        light = int(light_text)
        graph.add_edges_from(
            (light, int(neighbor)) for neighbor in neighbors_text.split(",")
        )

    centers = nx.center(graph)
    if len(centers) != 1:
        raise ValueError("connections do not have a unique graph center")

    return centers[0]


lines = open("day_06/0.in").read().splitlines()
print(find_middle(lines))
print(find_middle_networkx(lines))

