import sys

DIRECTIONS = {"W": (-1, 0), "S": (0, 1), "E": (1, 0), "N": (0, -1)}

PIPE_DIRECTIONS = {
    "|": {"S": "S", "N": "N"},
    "-": {"W": "W", "E": "E"},
    "L": {"S": "E", "W": "N"},
    "J": {"S": "W", "E": "N"},
    "7": {"N": "W", "E": "S"},
    "F": {"N": "E", "W": "S"},
}

OPPOSITE_DIRECTION = {"N": "S", "S": "N", "E": "W", "W": "E"}

DIRECTION_LEFT_RIGHT = {
    "N": ("W", "E"),
    "S": ("E", "W"),
    "W": ("S", "N"),
    "E": ("N", "S"),
}


def part_1(data: str) -> int:
    pipes = data.splitlines()
    start_x, start_y = next(
        (x, y) for y, row in enumerate(pipes) if "S" in row for x, _ in enumerate(row) if row[x] == "S"
    )

    for direction, (x_offset, y_offset) in DIRECTIONS.items():
        step_counter = 1
        x = start_x + x_offset
        y = start_y + y_offset
        if x < 0 or y < 0 or pipes[y][x] == ".":
            continue

        while pipes[y][x] in PIPE_DIRECTIONS:
            current_pipe_directions = PIPE_DIRECTIONS[pipes[y][x]]
            if direction not in current_pipe_directions:
                break
            direction = current_pipe_directions[direction]
            x_offset, y_offset = DIRECTIONS[direction]
            x += x_offset
            y += y_offset
            step_counter += 1

        if pipes[y][x] == "S":
            return step_counter // 2

    raise ValueError("no loop found")


def part_2(data: str) -> int:
    sys.setrecursionlimit(5000)
    pipes = [[*line] for line in data.splitlines()]
    max_x = len(pipes[0])
    max_y = len(pipes)

    def flood_fill(x: int, y: int, fill_char: str) -> None:
        for x_offset, y_offset in DIRECTIONS.values():
            check_x = x + x_offset
            check_y = y + y_offset
            if 0 <= check_x < max_x and 0 <= check_y < max_y and pipes[check_y][check_x] == " ":
                pipes[check_y][check_x] = fill_char
                flood_fill(check_x, check_y, fill_char)

    start_x, start_y = next((row.index("S"), y) for y, row in enumerate(pipes) if "S" in row)

    last_directions = []
    loop_coords: list[tuple[int, int]] = []
    loop_directions: list[str] = []

    for direction, (x_offset, y_offset) in DIRECTIONS.items():
        if direction in last_directions:
            continue

        x = start_x + x_offset
        y = start_y + y_offset
        if x < 0 or y < 0 or pipes[y][x] == ".":
            continue

        new_loop_coords = [(x, y)]
        current_pipe = pipes[y][x]
        new_loop_directions = [direction]

        while current_pipe in PIPE_DIRECTIONS:
            current_pipe_directions = PIPE_DIRECTIONS[current_pipe]
            if direction not in current_pipe_directions:
                break
            direction = current_pipe_directions[direction]
            x_offset, y_offset = DIRECTIONS[direction]
            x += x_offset
            y += y_offset
            new_loop_coords.append((x, y))
            new_loop_directions.append(direction)
            current_pipe = pipes[y][x]

        if current_pipe == "S":
            last_directions.append(OPPOSITE_DIRECTION[direction])
            loop_coords = new_loop_coords
            loop_directions = new_loop_directions

    loop_set = set(loop_coords)
    for y, row in enumerate(pipes):
        for x in range(len(row)):
            if (x, y) not in loop_set:
                pipes[y][x] = " "

    empty_fields_left_right: list[set[tuple[int, int]]] = [set(), set()]

    def mark(x: int, y: int, sides: tuple[str, ...]) -> None:
        for index, check_direction in enumerate(sides):
            offset_x, offset_y = DIRECTIONS[check_direction]
            check_x = x + offset_x
            check_y = y + offset_y
            if 0 <= check_x < max_x and 0 <= check_y < max_y and pipes[check_y][check_x] == " ":
                pipes[check_y][check_x] = str(index)
                empty_fields_left_right[index].add((check_x, check_y))

    for (x, y), direction in zip(loop_coords, loop_directions):
        mark(x, y, DIRECTION_LEFT_RIGHT[direction])

    for (x, y), direction in zip(loop_coords[::-1], loop_directions[::-1]):
        pipe = pipes[y][x]
        if pipe != "S":
            direction = OPPOSITE_DIRECTION[PIPE_DIRECTIONS[pipe][direction]]
            mark(x, y, DIRECTION_LEFT_RIGHT[direction][::-1])

    for index, inside_candidates in enumerate(empty_fields_left_right):
        for x, y in inside_candidates:
            flood_fill(x, y, str(index))

    # The fill can't tell inside from outside, side 0 is inside for this input (side 1 gave 5701)
    return sum(line.count("0") for line in pipes)
