from functools import cache


def part_1(data: str) -> int:
    patterns, _, *designs = data.splitlines()

    @cache
    def count(d: str) -> int:
        return d == "" or sum(
            count(d.removeprefix(pattern)) for pattern in patterns.split(", ") if d.startswith(pattern)
        )

    return sum(map(bool, map(count, designs)))


def part_2(data: str) -> int:
    patterns, _, *designs = data.splitlines()

    @cache
    def count(d: str) -> int:
        return d == "" or sum(
            count(d.removeprefix(pattern)) for pattern in patterns.split(", ") if d.startswith(pattern)
        )

    return sum(map(int, map(count, designs)))
