from collections import Counter
from math import prod

with open('2026 input') as file:
    lines = [int(line.strip()) for line in file]


counter = Counter(lines)

ids = []

counts = sorted(counter.values(), reverse=True)
for c in range(3):
    for k, v in counter.items():
        if v == counts[c]:
            ids.append(k)


print(f"Part 1: {prod(ids[:3])}")


counts = sorted(counter.values())
ids = []
c = 0
while len(ids) < 3:
    for k, v in counter.items():
        if v == counts[c] and k not in ids:
            ids.append(k)

    c += 1

print(f"Part 2: {prod(ids[:3])}")

'''
117314119
'''