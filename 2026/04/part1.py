#!/usr/bin/env python3

COLOURS = "roygbv"


def valid_code(code: str, instruction: str) -> bool:
    instr_len = len(instruction)
    for i, _ in enumerate(code):
        if code[i] != "?" and code[i] != instruction[i % instr_len]:
            return False

    return True


def rec(code: str, working: str, i: int = 0) -> str | None:
    if len(working) > 0 and valid_code(code, working):
        return working
    elif i >= len(code):
        return None

    # If spot i is definite then it must be that in the instruction
    if code[i] != "?":
        return rec(code, working + code[i], i + 1)

    # The spot can be any colour, try all colours and return the best
    instructions = []
    for colour in COLOURS:
        ret = rec(code, working + colour, i + 1)
        if ret is not None:
            instructions.append(ret)

    return min(instructions, key=len)


def find_instruction(code: str) -> str:
    return rec(code, "", 0)


def main():
    inp = None
    with open("input") as f:
        inp = [line.strip() for line in f.readlines()]

    print(sum(len(find_instruction(code)) for code in inp))


if __name__ == "__main__":
    main()
