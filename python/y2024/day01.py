from collections import Counter


def part_1(data: str) -> int:
    lines = data.splitlines()
    left_list, right_list = [], []

    for line in lines:
        left, right = map(int, line.split())
        left_list.append(left)
        right_list.append(right)

    left_list.sort()
    right_list.sort()

    return sum(abs(left - right) for left, right in zip(left_list, right_list))


def part_2(data: str) -> int:
    lines = data.splitlines()
    left_list, right_list = [], []

    for line in lines:
        left, right = map(int, line.split())
        left_list.append(left)
        right_list.append(right)

    return sum(left * Counter(right_list)[left] for left in left_list)
