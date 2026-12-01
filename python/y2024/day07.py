def solvable(target: int, numbers: list[int], concat: bool) -> bool:
    *rest, last = numbers
    if not rest:
        return target == last
    if target >= last and solvable(target - last, rest, concat):
        return True
    if last and target % last == 0 and solvable(target // last, rest, concat):
        return True
    t, s = str(target), str(last)
    return concat and len(t) > len(s) and t.endswith(s) and solvable(int(t[: -len(s)]), rest, concat)


def calibration(data: str, concat: bool) -> int:
    total = 0
    for line in data.splitlines():
        wanted, numbers = line.split(": ")
        if solvable(int(wanted), list(map(int, numbers.split())), concat):
            total += int(wanted)
    return total


def part_1(data: str) -> int:
    return calibration(data, False)


def part_2(data: str) -> int:
    return calibration(data, True)
