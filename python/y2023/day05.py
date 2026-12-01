import re


def parse(data: str) -> tuple[list[int], list[dict[range, range]]]:
    lines = data.splitlines()
    maps: list[dict[range, range]] = []

    for line in lines[2:]:
        if "map" in line:
            maps.append({})
        elif line != "":
            destination, source, length = map(int, line.split())
            maps[-1][range(source, source + length)] = range(destination, destination + length)

    return [int(seed) for seed in re.findall(r"\d+", lines[0])], maps


def part_1(data: str) -> int:
    seeds, maps = parse(data)

    def lookup_location(value: int) -> int:
        for current_map in maps:
            value = next(
                (
                    destination_range.start + (value - source_range.start)
                    for source_range, destination_range in current_map.items()
                    if value in source_range
                ),
                value,
            )
        return value

    return min(lookup_location(seed) for seed in seeds)


def part_2(data: str) -> int:
    seeds, maps = parse(data)
    ranges = [(start, start + length) for start, length in zip(seeds[::2], seeds[1::2])]

    for current_map in maps:
        mapped = []
        while ranges:
            start, end = ranges.pop()
            for source_range, destination_range in current_map.items():
                lo, hi = max(start, source_range.start), min(end, source_range.stop)
                if lo < hi:
                    offset = destination_range.start - source_range.start
                    mapped.append((lo + offset, hi + offset))
                    if start < lo:
                        ranges.append((start, lo))
                    if hi < end:
                        ranges.append((hi, end))
                    break
            else:
                mapped.append((start, end))
        ranges = mapped

    return min(start for start, _ in ranges)
