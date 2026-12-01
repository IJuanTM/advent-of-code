def parse(data: str) -> list[list[str]]:
    return [list(line.strip()) for line in data.splitlines()]


def part_1(data: str) -> int:
    grid = parse(data)
    count = 0
    target = "XMAS"

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            for dx, dy in [(0, 1), (1, 0), (1, 1), (1, -1)]:
                for direction in [1, -1]:
                    if (
                        0 <= i + direction * (len(target) - 1) * dx < len(grid)
                        and 0 <= j + direction * (len(target) - 1) * dy < len(grid[0])
                        and "".join(grid[i + k * direction * dx][j + k * direction * dy] for k in range(len(target)))
                        == target
                    ):
                        count += 1

    return count


def part_2(data: str) -> int:
    grid = parse(data)
    count = 0

    for i in range(len(grid) - 2):
        for j in range(len(grid[0]) - 2):
            if {
                "".join([grid[i + k][j + k] for k in range(3)]),
                "".join([grid[i + k][j + 2 - k] for k in range(3)]),
            } <= {"MAS", "SAM"}:
                count += 1

    return count
