from heapq import heappop, heappush


def part_1(data: str) -> int:
    blocks: list[int | None] = []
    for i, c in enumerate(data.strip()):
        blocks += [i // 2 if i % 2 == 0 else None] * int(c)

    left, right = 0, len(blocks) - 1
    while left < right:
        if blocks[left] is not None:
            left += 1
        elif blocks[right] is None:
            right -= 1
        else:
            blocks[left], blocks[right] = blocks[right], None

    return sum(i * b for i, b in enumerate(blocks) if b is not None)


def part_2(data: str) -> int:
    files = []
    gaps: list[list[int]] = [[] for _ in range(10)]
    pos = 0
    for i, c in enumerate(data.strip()):
        if i % 2 == 0:
            files.append((pos, int(c)))
        elif int(c):
            heappush(gaps[int(c)], pos)
        pos += int(c)

    total = 0
    for file_id in reversed(range(len(files))):
        start, size = files[file_id]
        candidates = [(gaps[g][0], g) for g in range(size, 10) if gaps[g]]
        if candidates and (best := min(candidates))[0] < start:
            start, gap_size = best
            heappop(gaps[gap_size])
            if gap_size > size:
                heappush(gaps[gap_size - size], start + size)
        total += file_id * (start * size + size * (size - 1) // 2)

    return total
