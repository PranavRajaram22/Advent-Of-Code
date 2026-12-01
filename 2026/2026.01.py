from collections import Counter
from math import prod

with open('2026 input') as file:
    lines = [int(line.strip()) for line in file]


counter = Counter(lines)

ids = sorted(list(counter.keys()), key=counter.get, reverse=True)
print(f'Part 1: {prod(ids[:3])}')

ids = list(reversed(ids))
print(f"Part 2: {prod(ids[:3])}")
