from math import prod


def parse(data: str) -> tuple[list[list[str]], list[str]]:
    lines_1 = [line.split() for line in data.splitlines()]
    lines_2 = [line.rstrip("\n") for line in data.splitlines()]
    return lines_1, lines_2


def part_1(data: str) -> int:
    lines_1, _ = parse(data)
    total = sum(
        sum(int(lines_1[j][col]) for j in range(len(lines_1) - 1))
        if lines_1[-1][col] == "+"
        else prod(int(lines_1[j][col]) for j in range(len(lines_1) - 1))
        for col in range(len(lines_1[0]))
    )
    return total


def part_2(data: str) -> int:
    _, lines_2 = parse(data)
    width = max(len(line) for line in lines_2)
    lines = [line.ljust(width) for line in lines_2]

    total = 0
    col = width - 1
    nums = []

    while col >= 0:
        num_str = "".join(lines[row][col] for row in range(len(lines) - 1) if lines[row][col] != " ")
        if num_str:
            nums.append(int(num_str))

        op = lines[-1][col]
        if op in "+*":
            total += sum(nums) if op == "+" else prod(nums)
            nums = []
            col -= 1

        col -= 1

    return total
