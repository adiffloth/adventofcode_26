# 1. Map any byte (0..255) -> color index (0..5)
byte_idx = [0] * 256
for i, ch in enumerate(b"roygbv"):
    byte_idx[ch] = i

# 2. Flattened 36-entry jump table: index = curr * 6 + nxt
jump = [((j - i - 1) % 6) + 1 for i in range(6) for j in range(6)]


def solve_fast(program: str) -> int:
    data = program.strip().encode("ascii")
    state_offset = 0  # starts at 'r' (index 0) -> offset 0
    total = 0
    b_map = byte_idx
    j_table = jump

    for b in data:
        nxt = b_map[b]
        total += j_table[state_offset + nxt]
        state_offset = nxt * 6

    return total


print(solve_fast(open('day_02/1.in').read()))
