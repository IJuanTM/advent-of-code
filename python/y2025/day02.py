def parse(data: str) -> list[tuple[int, ...]]:
    return [tuple(map(int, r.split("-"))) for r in data.strip().split(",")]


def part_1(data: str) -> int:
    ranges = parse(data)
    return sum(
        n
        for start, end in ranges
        for n in range(start, end + 1)
        if len(s := str(n)) % 2 == 0 and s[: len(s) // 2] == s[len(s) // 2 :]
    )


def part_2(data: str) -> int:
    ranges = parse(data)
    return sum(
        n
        for start, end in ranges
        for n in range(start, end + 1)
        if (s := str(n)) and any(len(s) % d == 0 and s == s[: len(s) // d] * d for d in range(2, len(s) + 1))
    )
