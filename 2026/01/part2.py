#!/usr/bin/env python3

inp = ""
with open("input") as f:
    inp = f.readlines()

maxs = None
counts = {}
for line in inp:
    num = int(line)
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1
    if maxs is None or num > maxs:
        maxs = num

mins = [(None, maxs)] * 3
for key, value in counts.items():
    for i in range(3):
        if value < mins[i][1]:
            mins.insert(i, (key, value))
            mins.pop()
            break

out = 1
for x, _ in mins:
    out *= x

print(out)
