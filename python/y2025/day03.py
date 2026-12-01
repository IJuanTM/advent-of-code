def parse(data: str) -> list[str]:
    return [line.strip() for line in data.splitlines()]


def part_1(data: str) -> int:
    banks = parse(data)
    return sum(max(int(bank[i] + bank[j]) for i in range(len(bank)) for j in range(i + 1, len(bank))) for bank in banks)


def part_2(data: str) -> int:
    banks = parse(data)
    total = 0

    for bank in banks:
        result = ""
        for length in range(12, 0, -1):
            digit = max(bank[: len(bank) - length + 1])
            bank = bank[bank.index(digit) + 1 :]
            result += digit
        total += int(result)

    return total
