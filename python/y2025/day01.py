def parse(data: str) -> list[int]:
    return [int(line[1:]) * (1 if line[0] == "R" else -1) for line in data.splitlines()]


def part_1(data: str) -> int:
    steps = parse(data)
    pos = 50
    return sum(1 for step in steps if (pos := (pos + step) % 100) == 0)


def part_2(data: str) -> int:
    steps = parse(data)
    pos = 50
    total = 0

    for step in steps:
        prev = pos
        new_pos = pos + step
        wraps = new_pos // 100 if new_pos >= 0 else -((-new_pos - 1) // 100 + 1)
        pos = new_pos % 100
        total += abs(wraps) - (prev == 0 and wraps < 0) + (pos == 0 and step < 0)

    return total
