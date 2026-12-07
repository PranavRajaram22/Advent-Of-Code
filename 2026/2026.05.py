from itertools import combinations_with_replacement, permutations
import sys
sys.setrecursionlimit(100000)  # Set a higher limit


with open('2026 input') as file:
    buttons = file.readline().split(" ")


for i, button in enumerate(buttons):
    buttons[i] = button[1:-1]


combs = list(combinations_with_replacement(buttons, 3))


def apply(num, button):
    if button == 'bksp':
        if len(str(num)) == 1:
            return 0
        return int(str(num)[:-1])
    elif button == 'oct':
        return int(oct(num)[2:])

    elif "->" in button:
        return int(str(num).replace(button.split("->")[0], button.split("->")[1]))

    elif '/' in button:
        return num//int(button[1:])

    elif '*' in button:
        return num*int(button[1:])

    else:
        return int(str(num) + button)


possible_nums = set()

for comb in combs:
    perms = permutations(comb)
    for perm in perms:
        num = 0
        for button in perm:
            num = apply(num, button)

        possible_nums.add(num)

print(f'Part 1: {sum(possible_nums)}')


adj = []
nums = []
def rec(num):
    for button in buttons:
        newnum = apply(num, button)
        if len(str(newnum)) <= 4 and newnum not in nums:
            adj.append([num, newnum])
            nums.append(newnum)
            rec(newnum)

rec(0)
print(f'Part 2: {sum(nums)}')