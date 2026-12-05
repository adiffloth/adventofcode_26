from collections import Counter

COLORS = "roygbv"


def solve_part2_direct(program: str) -> int:
    counts = Counter(program.strip())
    rem = [counts.get(c, 0) for c in COLORS]
    if sum(rem) == 0:
        return 0

    total = 0
    curr = 0  # starts at 'r' (index 0)

    # Starting color 'r' needs no incoming jump; all `k` copies give +6 each
    if rem[0] > 0:
        total += 6 * rem[0]
        rem[0] = 0

    # Visit remaining colors in descending order of forward jump distance from `curr`
    while any(x > 0 for x in rem):
        for offset in range(1, 6):
            cand = (curr - offset) % 6
            if rem[cand] > 0:
                k = rem[cand]
                jump_dist = 6 - offset
                total += jump_dist + 6 * (k - 1)
                rem[cand] = 0
                curr = cand
                break

    return total

print(solve_part2_direct(open('day_02/1.in').read()))
