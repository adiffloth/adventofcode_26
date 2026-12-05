def part1(grid: list[str]) -> int:
    E = len(grid)
    total = 0
    for r in range(E-1):
        row = grid[r]
        cols_seen = []
        for c2, ch in enumerate(row):
            if ch != "#":
                continue
            for c1 in cols_seen:
                w = c2 - c1
                r2 = r + w
                if r2 < E:
                    row2 = grid[r2]
                    if row2[c1] == "#" and row2[c2] == "#":
                        total += 1
            cols_seen.append(c2)
    return total

def part1_pruned(grid: list[str]) -> int:
    E = len(grid)
    total = 0
    for r in range(E - 1):
        row = grid[r]
        cols_seen = []
        max_w = E - 1 - r
        for c2, ch in enumerate(row):
            if ch != "#":
                continue
            min_c1 = c2 - max_w
            for c1 in reversed(cols_seen):
                if c1 < min_c1:
                    break
                w = c2 - c1
                row2 = grid[r + w]
                if row2[c2] == "#" and row2[c1] == "#":
                    total += 1
            cols_seen.append(c2)
    return total

def part_2(grid: list[str]) -> int:
    """Count all grid-aligned and rotated squares with '#' at all 4 corners (no pruning)."""
    E = len(grid)
    trees = [(r, c) for r in range(E) for c in range(E) if grid[r][c] == "#"]
    tree_set = set(trees)
    directed_sides = 0

    for r1, c1 in trees:
        for r2, c2 in trees:
            if r1 == r2 and c1 == c2:
                continue
            dr = r2 - r1
            dc = c2 - c1
            r3, c3 = r1 - dc, c1 + dr
            r4, c4 = r2 - dc, c2 + dr
            if (
                0 <= r3 < E
                and 0 <= c3 < E
                and 0 <= r4 < E
                and 0 <= c4 < E
                and (r3, c3) in tree_set
                and (r4, c4) in tree_set
            ):
                directed_sides += 1

    return directed_sides // 4

def part_2_pruned(grid: list[str]) -> int:
    """Count all grid-aligned and rotated 4-corner '#' squares with symmetry and bounds pruning."""
    E = len(grid)
    trees = [(r, c) for r in range(E) for c in range(E) if grid[r][c] == "#"]
    tree_set = set(trees)
    n = len(trees)
    hits = 0

    for i in range(n):
        r1, c1 = trees[i]
        for j in range(i + 1, n):
            r2, c2 = trees[j]
            dr = r2 - r1
            dc = c2 - c1

            # Perpendicular orientation 1: (-dc, dr)
            r3, c3 = r1 - dc, c1 + dr
            if 0 <= r3 < E and 0 <= c3 < E and (r3, c3) in tree_set:
                r4, c4 = r2 - dc, c2 + dr
                if 0 <= r4 < E and 0 <= c4 < E and (r4, c4) in tree_set:
                    hits += 1

            # Perpendicular orientation 2: (+dc, -dr)
            r3b, c3b = r1 + dc, c1 - dr
            if 0 <= r3b < E and 0 <= c3b < E and (r3b, c3b) in tree_set:
                r4b, c4b = r2 + dc, c2 - dr
                if 0 <= r4b < E and 0 <= c4b < E and (r4b, c4b) in tree_set:
                    hits += 1

    return hits // 4

if __name__ == "__main__":
    lines = open('day_03/0.in').read().splitlines()
    print(f"Part 1 (naive): \t{part1(lines)}")
    print(f"Part 1 (pruned): \t{part1_pruned(lines)}")
    print(f"Part 2 (naive): \t{part_2(lines)}")
    print(f"Part 2 (pruned): \t{part_2_pruned(lines)}")
