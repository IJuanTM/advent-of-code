type Platform = tuple[tuple[str, ...], ...]


def parse(data: str) -> Platform:
    return tuple(tuple(line.strip()) for line in data.splitlines())


def north_tilt(platform: Platform) -> Platform:
    res = [list(row) for row in platform]
    for i, row in enumerate(res):
        for j, cell in enumerate(row):
            if cell == "O":
                row_index = i
                while row_index > 0 and res[row_index - 1][j] == ".":
                    row_index -= 1
                res[i][j], res[row_index][j] = res[row_index][j], cell
    return tuple(tuple(row) for row in res)


def west_tilt(platform: Platform) -> Platform:
    res = [list(row) for row in platform]
    for i, row in enumerate(res):
        for j, cell in enumerate(row):
            if cell == "O":
                col_index = j
                while col_index > 0 and row[col_index - 1] == ".":
                    col_index -= 1
                res[i][j], res[i][col_index] = row[col_index], cell
    return tuple(tuple(row) for row in res)


def south_tilt(platform: Platform) -> Platform:
    res = [list(row) for row in platform]
    for i in range(len(res) - 1, -1, -1):
        for j, cell in enumerate(res[i]):
            if cell == "O":
                row_index = i
                while row_index < len(res) - 1 and res[row_index + 1][j] == ".":
                    row_index += 1
                res[i][j], res[row_index][j] = res[row_index][j], res[i][j]
    return tuple(tuple(row) for row in res)


def east_tilt(platform: Platform) -> Platform:
    res = [list(row) for row in platform]
    for i, row in enumerate(res):
        for j in range(len(row) - 1, -1, -1):
            if row[j] == "O":
                col_index = j
                while col_index < len(row) - 1 and row[col_index + 1] == ".":
                    col_index += 1
                res[i][j], res[i][col_index] = row[col_index], row[j]
    return tuple(tuple(row) for row in res)


def north_load(platform: Platform) -> int:
    return sum(len(platform) - i for i, row in enumerate(platform) for cell in row if cell == "O")


def part_1(data: str) -> int:
    return north_load(north_tilt(parse(data)))


def part_2(data: str) -> int:
    platform = parse(data)
    cache: dict[Platform, Platform] = {}
    is_cycle = False

    def tilt_cycle_cached(platform: Platform) -> Platform:
        nonlocal is_cycle
        if platform in cache:
            is_cycle = True
            return cache[platform]
        result = east_tilt(south_tilt(west_tilt(north_tilt(platform))))
        cache[platform] = result
        return result

    while not is_cycle:
        platform = tilt_cycle_cached(platform)

    start = platform
    cycle_length = 1
    platform = tilt_cycle_cached(platform)

    while platform != start:
        platform = tilt_cycle_cached(platform)
        cycle_length += 1

    remaining_cycles = (1_000_000_000 - (len(cache) + 1)) % cycle_length

    platform = start
    for _ in range(remaining_cycles):
        platform = tilt_cycle_cached(platform)

    return north_load(platform)
