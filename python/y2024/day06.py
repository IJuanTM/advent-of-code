def parse(data: str) -> list[list[str]]:
    return [list(line) for line in data.splitlines()]


def part_1(data: str) -> int:
    grid = parse(data)
    new_grid = [row[:] for row in grid]
    a, b = next([i, j] for i, row in enumerate(new_grid) for j, cell in enumerate(row) if cell == "^")
    direction = [-1, 0]
    count = 0

    while 0 <= a < len(new_grid) and 0 <= b < len(new_grid[0]):
        if new_grid[a][b] != "X":
            count += 1
            new_grid[a][b] = "X"

        if 0 <= a + direction[0] < len(new_grid) and 0 <= b + direction[1] < len(new_grid[0]):
            next_field = new_grid[a + direction[0]][b + direction[1]]
        else:
            next_field = None

        if next_field == "#":
            direction.reverse()
            direction[1] *= -1

        a += direction[0]
        b += direction[1]

    return count


def look_ahead(data: list[list[str]], pos: list[int]) -> str | None:
    return data[pos[0]][pos[1]] if 0 <= pos[0] < len(data) and 0 <= pos[1] < len(data[0]) else None


def rotate_right(direction: list[int]) -> list[int]:
    direction[:] = [direction[1], -direction[0]]
    return direction


def part_2(data: str) -> int:
    grid = parse(data)
    new_grid = [row[:] for row in grid]
    a, b = next((i, j) for i, row in enumerate(new_grid) for j, val in enumerate(row) if val == "^")
    direction = [-1, 0]
    count = 0

    while 0 <= a < len(new_grid) and 0 <= b < len(new_grid[0]):
        while look_ahead(new_grid, [a + direction[0], b + direction[1]]) == "#":
            rotate_right(direction)

        ahead_a, ahead_b = a + direction[0], b + direction[1]

        if look_ahead(new_grid, [ahead_a, ahead_b]) is None:
            break

        if new_grid[ahead_a][ahead_b] == ".":
            new_grid[ahead_a][ahead_b] = "#"

            temp_a, temp_b, temp_direction = a, b, direction[:]
            path = set()

            while 0 <= temp_a < len(new_grid) and 0 <= temp_b < len(new_grid[0]):
                while look_ahead(new_grid, [temp_a + temp_direction[0], temp_b + temp_direction[1]]) == "#":
                    seen = (temp_a, temp_b, temp_direction[0], temp_direction[1])

                    if seen in path:
                        count += 1
                        break

                    path.add(seen)
                    rotate_right(temp_direction)
                else:
                    temp_a += temp_direction[0]
                    temp_b += temp_direction[1]
                    continue
                break

            new_grid[ahead_a][ahead_b] = ""

        a += direction[0]
        b += direction[1]

    return count
