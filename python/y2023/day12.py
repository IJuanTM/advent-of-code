import re
from functools import cache


@cache
def arrangements(pattern: str, *res: re.Pattern[str]) -> int:
    if not res:
        return 0 if "#" in pattern else 1

    matches = 0
    index = 0

    while (m := res[0].search(pattern[index:])) and "#" not in pattern[: index + m.start()]:
        matches += arrangements(pattern[index + m.end() - 1 :], *res[1:])
        index += m.start() + 1

    return matches


def total_arrangements(data: str, folds: int) -> int:
    total = 0

    for line in data.splitlines():
        if not line.strip():
            continue
        pattern, spring_lens = line.split()
        pattern = "?".join((pattern,) * folds)
        spring_res = [re.compile(f"[.?][#?]{{{int(s)}}}[.?]") for s in spring_lens.split(",") * folds]
        total += arrangements(f".{pattern}.", *spring_res)

    return total


def part_1(data: str) -> int:
    return total_arrangements(data, 1)


def part_2(data: str) -> int:
    return total_arrangements(data, 5)
