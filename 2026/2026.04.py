from copy import copy
from itertools import batched
from functions_i_use_a_lot import transpose


def dec2hex(num):
    if num == 0:
        return 0
    ans = ""
    while num > 0:
        ans = str(num%6) + ans
        num //= 6
    return int(ans)

letters = ['r', 'o', 'y', 'g', 'b', 'v']

def check(barcode):
    for length in range(1, len(barcode)+1):
        groups = batched(barcode, length)
        groups = list(groups)
        while len(groups[-1]) < len(groups[0]):
            groups[-1] = (*groups[-1], "?")
        groups = transpose(groups)
        if all(len(set(group)) == 1 or (len(set(group)) == 2 and "?" in group) for group in groups):
            return length

with open('2026 input') as file:
    barcodes = [line.strip() for line in file]

total = 0

for barcode in barcodes:
    total += check(barcode)

print(f"Part 1: {total}")

with open('2026 input') as file:
    barcode = [line.strip() for line in file]

barcode = ''.join(barcode)

print(f"Part 2: {check(barcode)}")
