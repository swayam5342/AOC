from collections import Counter
from math import prod

with open("data") as f:
    ids = [int(line) for line in f if line.strip()]

top3 = Counter(ids).most_common(3)
print(top3)
print(prod(i for i, _ in top3))
