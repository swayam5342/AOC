from collections import Counter


def best_distance(program: str) -> int:
    order = "roygbv"
    pos: dict[str, int] = {c: i for i, c in enumerate(order)}
    counts: Counter[str] = Counter(c for c in program if c in pos)
    cur = 0
    total = 0
    remaining = sum(counts.values())

    while remaining:
        best_d, best_c = -1, None
        for c, n in counts.items():
            if n == 0:
                continue
            d = (pos[c] - cur) % 6
            if d == 0:
                d = 6
            if d > best_d:
                best_d, best_c = d, c
        counts[best_c] -= 1  # type:ignore
        remaining -= 1
        total += best_d
        cur = pos[best_c]  # type:ignore
    return total


if __name__ == "__main__":
    with open("data") as f:
        print(best_distance(f.read()))
