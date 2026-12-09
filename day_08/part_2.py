from math import isqrt

lines = open("day_08/0.in").read().splitlines()
seed = lines[0].split(': ')[1]
pw_start = int(lines[1].split(': ')[1]) + 100000000000000
pw_len = int(lines[2].split(': ')[1])


def char_at(p):
    # 1-indexed position p -> letter, by walking back to the step that wrote it
    L = len(seed)
    while p > L:
        # smallest step k with L + k(k+1)/2 >= p
        k = (isqrt(8 * (p - L) + 1) - 1) // 2
        if L + k * (k + 1) // 2 < p:
            k += 1
        # step k wrote positions prev+1..prev+k as reversed copy of k..2k-1
        p = 2 * k + L + k * (k - 1) // 2 - p
    return seed[p - 1]


print(''.join(char_at(pw_start + i) for i in range(pw_len)))
