from collections.abc import Sequence


def mirror(pat: Sequence[Sequence[str]], smudges: int) -> int:
    for i in range(1, len(pat[0])):
        if sum(sum(x != y for x, y in zip(row[:i][::-1], row[i:])) for row in pat) == smudges:
            return i
    return 0


def summarize(data: str, smudges: int) -> int:
    patterns = [block.splitlines() for block in data.split("\n\n")]
    return sum(mirror(pat, smudges) + 100 * mirror(list(zip(*pat)), smudges) for pat in patterns)


def part_1(data: str) -> int:
    return summarize(data, 0)


def part_2(data: str) -> int:
    return summarize(data, 1)
