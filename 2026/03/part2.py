#!/usr/bin/env python3

inp = None
with open("input") as f:
    inp = f.readlines()

trees = []
for line in inp:
    trees.append([char == "#" for char in line.strip()])

height = len(trees)
width = len(trees[0])

total = 0
for row in range(height-1):
    for col in range(width-1):
        if not trees[row][col]:
            continue

        for dx in range(1, width-col, 1):
            for dy in range(0, height-row, 1):
                square = True

                row_idx = row
                col_idx = col
                for x in range(3):
                    match x:
                        case 0:
                            col_idx += dx
                            row_idx += dy
                        case 1:
                            col_idx -= dy
                            row_idx += dx
                        case 2:
                            col_idx -= dx
                            row_idx -= dy
                    if row_idx < 0 or row_idx >= height or \
                       col_idx < 0 or col_idx >= width or \
                       not trees[row_idx][col_idx]:
                        square = False
                        break
                if square:
                    total += 1


print(total)
