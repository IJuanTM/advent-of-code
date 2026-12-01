def move(grid_dict: dict[complex, str], p: complex, d: complex) -> bool | None:
    p += d

    if all(
        [
            grid_dict[p] != "[" or move(grid_dict, p + 1, d) and move(grid_dict, p, d),
            grid_dict[p] != "]" or move(grid_dict, p - 1, d) and move(grid_dict, p, d),
            grid_dict[p] != "O" or move(grid_dict, p, d),
            grid_dict[p] != "#",
        ]
    ):
        grid_dict[p], grid_dict[p - d] = grid_dict[p - d], grid_dict[p]
        return True

    return None


def part_1(data: str) -> int:
    grid, moves = data.split("\n\n")
    cells = {i + j * 1j: c for j, r in enumerate(grid.split()) for i, c in enumerate(r)}
    (pos,) = [p for p in cells if cells[p] == "@"]

    for m in moves.replace("\n", ""):
        direction = {"<": -1, ">": +1, "^": -1j, "v": +1j}[m]
        c = cells.copy()

        if move(cells, pos, direction):
            pos += direction
        else:
            cells = c

    ans = sum(pos for pos in cells if cells[pos] in "O[")
    return int(ans.real + ans.imag * 100)


def part_2(data: str) -> int:
    grid, moves = data.split("\n\n")
    widened = grid.replace("#", "##").replace(".", "..").replace("O", "[]").replace("@", "@.")
    cells = {i + j * 1j: c for j, r in enumerate(widened.split()) for i, c in enumerate(r)}
    (pos,) = [p for p in cells if cells[p] == "@"]

    for m in moves.replace("\n", ""):
        direction = {"<": -1, ">": +1, "^": -1j, "v": +1j}[m]
        c = cells.copy()

        if move(cells, pos, direction):
            pos += direction
        else:
            cells = c

    ans = sum(pos for pos in cells if cells[pos] in "O[")
    return int(ans.real + ans.imag * 100)
