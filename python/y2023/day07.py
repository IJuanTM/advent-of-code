from collections import Counter

LOOKUP_TABLE = {(5,): 7, (1, 4): 6, (2, 3): 5, (1, 1, 3): 4, (1, 2, 2): 3, (1, 1, 1, 2): 2, (1, 1, 1, 1, 1): 1}


def parse(data: str) -> tuple[list[str], list[int]]:
    lines = data.splitlines()
    return [line.split()[0] for line in lines], [int(line.split()[1]) for line in lines]


def total_winnings(hands: list[str], bids: list[int], hand_types: list[tuple[int, str]], card_order: list[str]) -> int:
    grouped_hands: dict[int, list[str]] = {}
    for hand_type in sorted(hand_types):
        grouped_hands.setdefault(hand_type[0], []).append(hand_type[1])

    ranks = [0] * len(hands)
    rank = 1
    for group in grouped_hands.values():
        for hand in sorted(group, key=lambda s: [card_order.index(c) for c in s]):
            ranks[hands.index(hand)] = rank
            rank += 1

    return sum(bid * rank for bid, rank in zip(bids, ranks))


def part_1(data: str) -> int:
    hands, bids = parse(data)
    hand_types = [(LOOKUP_TABLE[tuple(sorted(Counter(hand).values()))], hand) for hand in hands]
    return total_winnings(hands, bids, hand_types, ["2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"])


def part_2(data: str) -> int:
    hands, bids = parse(data)
    hand_types = []

    for hand in hands:
        count = Counter(hand)
        if len(count) == 1 and "J" in count:
            hand_types.append((7, hand))
            continue
        by_count = sorted(count, key=lambda card: count[card])
        biggest_card = by_count[-1] if by_count[-1] != "J" else by_count[-2]
        count[biggest_card] += count.get("J", 0)
        count.pop("J", None)
        hand_types.append((LOOKUP_TABLE[tuple(sorted(count.values()))], hand))

    return total_winnings(
        hands, bids, hand_types, ["J", "2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"]
    )
