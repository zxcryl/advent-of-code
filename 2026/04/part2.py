#!/usr/bin/env python3

COLOURS = "roygbv"


def find_instruction(code: str) -> str:
    length = 1
    working = [None]

    i = 0
    while i < length:
        j = i
        symbol = None
        while j < len(code):
            if code[j] != "?":
                if symbol is not None and code[j] != symbol:
                    break
                symbol = code[j]
            j += length
        else:
            working[i] = symbol
            i += 1
            continue
        i = 0
        length += 1
        working = [None] * length

    return "".join("r" if inst is None else inst for inst in working)


def main():
    inp = None
    with open("input") as f:
        inp = "".join(line.strip() for line in f.readlines())

    print(len(find_instruction(inp)))


if __name__ == "__main__":
    main()
