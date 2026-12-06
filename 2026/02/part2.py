#!/usr/bin/env python3

inp = ""
with open("input") as f:
    inp = f.readlines()

flags = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

route = "".join("".join(inp).splitlines())

sorted_route = sorted(route, reverse=True, key=lambda x: 6 if x == "r" else flags[x])
route_flags = [ flags[flag] for flag in sorted_route ]

total = curr_flag = 0
for next_flag in route_flags:
    total += 1
    curr_flag += 1
    curr_flag %= 6
    while curr_flag != next_flag:
        total += 1
        curr_flag += 1
        curr_flag %= 6

print(total)
