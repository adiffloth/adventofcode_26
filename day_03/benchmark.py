from pathlib import Path
from timeit import repeat

from part_12 import part1, part1_pruned, part_2, part_2_pruned


def compare(name, naive, pruned, grid, runs=5):
    naive_result = naive(grid)
    pruned_result = pruned(grid)
    if naive_result != pruned_result:
        raise ValueError(
            f"{name} results differ: naive={naive_result}, pruned={pruned_result}"
        )

    naive_times = repeat(lambda: naive(grid), repeat=runs, number=1)
    pruned_times = repeat(lambda: pruned(grid), repeat=runs, number=1)
    naive_avg = sum(naive_times) / runs
    pruned_avg = sum(pruned_times) / runs
    print(f"{name}: both return {naive_result} ({runs} runs)")
    for label, times in (("naive", naive_times), ("pruned", pruned_times)):
        print(
            f"  {label}: avg={sum(times) / runs * 1000:.3f} ms, "
            f"min={min(times) * 1000:.3f} ms, max={max(times) * 1000:.3f} ms"
        )
    print(f"  naive / pruned: {naive_avg / pruned_avg:.2f}x")


if __name__ == "__main__":
    lines = (Path(__file__).parent / "0.in").read_text().splitlines()
    compare("Part 1", part1, part1_pruned, lines)
    compare("Part 2", part_2, part_2_pruned, lines)
