from collections import Counter
from math import prod

with open("data") as f:
    ids = [int(line) for line in f if line.strip()]

bottom3 = Counter(ids).most_common()[-3:]
print(bottom3)
print(prod(i for i, _ in bottom3))
