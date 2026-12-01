from collections import Counter, defaultdict


def parse(data: str) -> Counter[int]:
    return Counter(map(int, data.strip().split()))


def solve(stones_copy: dict[int, int], blinks: int) -> int:
    for _ in range(blinks):
        new_stones: defaultdict[int, int] = defaultdict(int)

        for stone, count in stones_copy.items():
            stone_str = str(stone)
            n = len(stone_str)

            if stone == 0:
                children = [1]
            elif n % 2 == 0:
                mid = n // 2
                children = [int(stone_str[:mid]), int(stone_str[mid:])]
            else:
                children = [stone * 2024]

            for child in children:
                new_stones[child] += count

        stones_copy = new_stones

    return sum(stones_copy.values())


def part_1(data: str) -> int:
    stones = parse(data)
    return solve(stones.copy(), 25)


def part_2(data: str) -> int:
    stones = parse(data)
    return solve(stones.copy(), 75)
