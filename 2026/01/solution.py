#!/usr/bin/env python3

inp = ""
with open("input") as f:
    inp = f.readlines()


counts = {}
for line in inp:
    num = int(line)
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

maxs = [(None, 0)] * 3
for key, value in counts.items():
    for i in range(3):
        if value > maxs[i][1]:
            maxs.insert(i, (key, value))
            maxs.pop()
            break

out = 1
for x, _ in maxs:
    out *= x

print(out)
