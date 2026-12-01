import re


def part_1(data: str) -> int:
    return sum(int(x) * int(y) for x, y in re.compile(r"mul\((\d+),(\d+)\)").findall(data))


def part_2(data: str) -> int:
    total = 0
    position = 0
    enabled = True

    for mul_match in re.compile(r"mul\((\d+),(\d+)\)").finditer(data):
        while position < mul_match.start():
            control = re.compile(r"(do\(\)|don't\(\))").search(data, position)
            if control and control.start() < mul_match.start():
                enabled = control.group() == "do()"
                position = control.end()
            else:
                break

        if enabled:
            total += int(mul_match.group(1)) * int(mul_match.group(2))

    return total
