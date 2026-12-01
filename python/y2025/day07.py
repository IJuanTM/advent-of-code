def parse(data: str) -> list[str]:
    return [line.rstrip("\n") for line in data.splitlines()]


def part_1(data: str) -> int:
    grid = parse(data)
    start_col = grid[0].index("S")
    beams = {start_col}
    splits = 0

    for row in range(1, len(grid)):
        new_beams = set()
        for col in beams:
            if grid[row][col] == "^":
                splits += 1
                if col > 0:
                    new_beams.add(col - 1)
                if col < len(grid[row]) - 1:
                    new_beams.add(col + 1)
            else:
                new_beams.add(col)
        beams = new_beams

    return splits


def part_2(data: str) -> int:
    grid = parse(data)
    start_col = grid[0].index("S")
    positions = {start_col: 1}

    for row in range(1, len(grid)):
        new_positions: dict[int, int] = {}
        for col, count in positions.items():
            if grid[row][col] == "^":
                if col > 0:
                    new_positions[col - 1] = new_positions.get(col - 1, 0) + count
                if col < len(grid[row]) - 1:
                    new_positions[col + 1] = new_positions.get(col + 1, 0) + count
            else:
                new_positions[col] = new_positions.get(col, 0) + count
        positions = new_positions

    return sum(positions.values())
