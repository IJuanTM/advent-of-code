import re


def part_1(data: str) -> int:
    schematics = data.splitlines()
    total = 0

    for i in range(len(schematics)):
        for match in re.finditer(r"\d+", schematics[i]):
            if any(
                0 <= i + k < len(schematics)
                and 0 <= j + l < len(schematics)
                and not schematics[i + k][j + l].isdigit()
                and schematics[i + k][j + l] != "."
                for j in range(*match.span())
                for k in range(-1, 2)
                for l in range(-1, 2)
            ):
                total += int(match.group())

    return total


def part_2(data: str) -> int:
    schematics = data.splitlines()
    adj: list[list[list[int]]] = [[[] for _ in range(len(schematics))] for _ in range(len(schematics))]

    for i in range(len(schematics)):
        for match in re.finditer(r"\d+", schematics[i]):
            for j in range(*match.span()):
                for k in range(-1, 2):
                    for l in range(-1 if j == match.span()[0] else 0, 1 if j < match.span()[1] - 1 else 2):
                        if (
                            0 <= i + k < len(schematics)
                            and 0 <= j + l < len(schematics)
                            and schematics[i + k][j + l] == "*"
                        ):
                            adj[i + k][j + l].append(int(match.group()))

    return sum(
        adj[x][y][0] * adj[x][y][1]
        for x in range(len(schematics))
        for y in range(len(schematics))
        if len(adj[x][y]) == 2
    )
