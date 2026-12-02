from math import prod


def ranked(data: str) -> list[int]:
    counts: dict[int, int] = {}
    for line in data.splitlines():
        id_ = int(line)
        counts[id_] = counts.get(id_, 0) + 1
    return sorted(counts, key=counts.__getitem__)


def part_1(data: str) -> int:
    return prod(ranked(data)[-3:])


def part_2(data: str) -> int:
    return prod(ranked(data)[:3])
