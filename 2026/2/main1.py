def total_distance(program: str) -> int:
    order = "roygbv"
    pos = {c: i for i, c in enumerate(order)}
    cur = 0
    total = 0
    for ch in program.strip():
        if ch not in pos:
            continue
        d = (pos[ch] - cur) % 6
        if d == 0:
            d = 6
        total += d
        cur = pos[ch]
    return total


if __name__ == "__main__":
    with open("data") as f:
        print(total_distance(f.read()))
