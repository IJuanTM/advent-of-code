from itertools import pairwise


def parse(data: str) -> list[list[int]]:
    return [list(map(int, line.split())) for line in data.splitlines()]


def part_1(data: str) -> int:
    reports = parse(data)
    safe_reports = 0

    for report in reports:
        differences = [b - a for a, b in pairwise(report)]

        valid_differences = all(1 <= diff <= 3 for diff in differences) or all(-3 <= diff <= -1 for diff in differences)

        consistent_trend = all(diff > 0 for diff in differences) or all(diff < 0 for diff in differences)

        if valid_differences and consistent_trend:
            safe_reports += 1

    return safe_reports


def part_2(data: str) -> int:
    reports = parse(data)
    safe_reports = 0

    for report in reports:
        differences = [b - a for a, b in pairwise(report)]

        # Check if the report is already safe
        if all(1 <= diff <= 3 for diff in differences) or all(-3 <= diff <= -1 for diff in differences):
            safe_reports += 1
            continue

        # Check if removing one level makes the report safe
        for i in range(len(report)):
            modified_differences = [
                b - a for a, b in zip(report[:i] + report[i + 1 :], (report[:i] + report[i + 1 :])[1:])
            ]

            if all(1 <= diff <= 3 for diff in modified_differences) or all(
                -3 <= diff <= -1 for diff in modified_differences
            ):
                safe_reports += 1
                break

    return safe_reports
