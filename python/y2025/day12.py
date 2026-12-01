def parse(data: str) -> list[str]:
    return [line.rstrip("\n") for line in data.splitlines()]


def part_1(data: str) -> int:
    lines = parse(data)
    present_sizes: list[int] = []
    i = 0

    while len(present_sizes) < 6 and i < len(lines):
        if lines[i].endswith(":"):
            i += 1
            size = 0
            while i < len(lines) and lines[i] and not lines[i].endswith(":") and "x" not in lines[i]:
                size += lines[i].count("#")
                i += 1
            present_sizes.append(size)
        else:
            i += 1

    count = 0
    while i < len(lines):
        if lines[i] and "x" in lines[i] and ":" in lines[i]:
            delim = lines[i].index(":")
            w, h = map(int, lines[i][:delim].split("x"))
            presents = list(map(int, lines[i][delim + 2 :].split()))

            total_area = sum(presents[j] * present_sizes[j] for j in range(len(presents)))

            if w * h >= total_area:
                count += 1
        i += 1

    return count
