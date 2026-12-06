from collections import Counter
from math import prod

id_counter = Counter(int(line) for line in open('day_01/0.in').read().splitlines())

print(prod(id for id, _ in id_counter.most_common()[:-4:-1]))
