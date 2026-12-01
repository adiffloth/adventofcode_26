from collections import Counter
from math import prod

id_counter = Counter(int(line) for line in open('day_01/1.in').read().splitlines())  # noqa: SIM115

print(prod(id for id, _ in id_counter.most_common()[:-4:-1]))
