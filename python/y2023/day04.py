def part_1(data: str) -> int:
    total = 0

    for line in data.splitlines():
        count = len(set(line.split("|")[0].split(":")[1].split()) & set(line.split("|")[1].split()))

        if count > 0:
            total += pow(2, count - 1)

    return total


def part_2(data: str) -> int:
    lines = data.splitlines()
    cards = [1] * len(lines)

    for index, line in enumerate(lines):
        count = len(
            [number for number in line.split("|")[1].split() if number in line.split("|")[0].split(":")[1].split()]
        )

        for i in range(count):
            cards[index + i + 1] += cards[index]

    return sum(cards)
