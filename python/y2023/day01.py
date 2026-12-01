import re

import regex

WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def part_1(data: str) -> int:
    numbers = []

    for line in data.splitlines():
        digits = re.findall(r"\d", line)
        numbers.append(digits[0] + digits[-1])

    return sum(map(int, numbers))


def part_2(data: str) -> int:
    numbers = []

    for line in data.splitlines():
        digits = [
            str(WORDS.index(number) + 1) if number in WORDS else number
            for number in regex.findall(r"(?:one|two|three|four|five|six|seven|eight|nine|\d)", line, overlapped=True)
        ]
        first_digit = int(digits[0])
        numbers.append(str(first_digit) + str(int(digits[-1]) if len(digits) > 1 else first_digit))

    return sum(map(int, numbers))
