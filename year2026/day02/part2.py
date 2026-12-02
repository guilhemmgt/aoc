def solve(instructions: str) -> int:
    rearranged_counts = [instructions.count(c) for c in "rvbgyo"]  # roygbv

    dist = 0
    prev_i = 0
    for i in range(len(rearranged_counts)):
        count = rearranged_counts[i]
        if count == 0:
            continue
        dist += (prev_i - i) % 6 or 6
        dist += 6 * (count - 1)
        prev_i = i
    return dist


assert solve("rybryb") == 32
assert solve("vrvbvg") == 33
assert solve("groovyyoyo") == 55
assert solve("roygbvroygbvroygbv") == 103


with open("input") as f:
    print(solve(f.readline().strip()))
