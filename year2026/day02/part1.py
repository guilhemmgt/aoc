def solve(instructions: str) -> int:
    pattern = "roygbv"

    dist = 0
    current_idx = 0
    for instr in instructions:
        next_idx = pattern.index(instr)
        dist += (next_idx - current_idx) % 6 or 6
        current_idx = next_idx

    return dist


assert solve("obbvb") == 16
assert solve("roygbv") == 11
assert solve("vbgyor") == 30
assert solve("vvvvvv") == 35


with open("input") as f:
    print(solve(f.readline().strip()))
