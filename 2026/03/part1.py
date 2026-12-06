#!/usr/bin/env python3

inp = None
with open("input") as f:
    inp = f.readlines()

trees = []
for line in inp:
    trees.append([char == "#" for char in line])

width = len(trees)
height = len(trees[0])

total = 0
for row in range(width-1):
    for col in range(height-1):
        if not trees[row][col]:
            continue

        for size in range(1, min(width-row, height-col), 1):
            if trees[row+size][col] and \
               trees[row][col+size] and \
               trees[row+size][col+size]:
                total += 1

print(total)
