from collections import Counter

with open('2026 input') as file:
    line = file.readline().strip()

line = list(line)


colors = ['r', 'o', 'y', 'g', 'b', 'v']

curr = 'r'
totaldist = 0
for point in line:
    curridx = colors.index(curr)
    newidx = colors.index(point)
    if newidx-curridx > 0:
        totaldist += newidx-curridx
    else:
        totaldist += 6+(newidx-curridx)
    curr = point

print(f"Part 1: {totaldist}")
counts = Counter(line)

curr = 'r'
totaldist = 0
while not all(c == 0 for c in counts.values()):
    possibledists = dict()
    curridx = colors.index(curr)
    for possiblepoint, count in counts.items():
        if count > 0:
            possible_new_idx = colors.index(possiblepoint)
            if possible_new_idx - curridx > 0:
                max_dist_for_possible_point = possible_new_idx-curridx
            else:
                max_dist_for_possible_point = 6+(possible_new_idx-curridx)

            possibledists[possiblepoint] = max_dist_for_possible_point

    list_of_points_sorted_by_dist = list(sorted(list(possibledists.keys()), key=possibledists.get, reverse=True))
    max_point = list_of_points_sorted_by_dist[0]
    curr = max_point
    counts[curr] -= 1
    totaldist += possibledists[max_point]


print(f"Part 2: {totaldist}")