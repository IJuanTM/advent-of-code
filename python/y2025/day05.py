def parse(data: str) -> tuple[list[tuple[int, ...]], list[int]]:
    parts = data.strip().split("\n\n")
    ranges = [tuple(map(int, line.split("-"))) for line in parts[0].split("\n")]
    ids = [int(line) for line in parts[1].split("\n")]
    return ranges, ids


def part_1(data: str) -> int:
    ranges, ids = parse(data)
    return sum(1 for i in ids if any(start <= i <= end for start, end in ranges))


def part_2(data: str) -> int:
    ranges, _ = parse(data)
    sorted_ranges = sorted(ranges)
    current_start, current_end = sorted_ranges[0]

    count = 0
    for start, end in sorted_ranges[1:]:
        if start <= current_end + 1:
            current_end = max(current_end, end)
        else:
            count += current_end - current_start + 1
            current_start, current_end = start, end

    count += current_end - current_start + 1
    return count
