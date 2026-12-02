with open("input") as f:
    input = [int(x) for x in f.readlines()]

counts: dict[int, int] = {}

for x in input:
    counts[x] = counts.get(x, 0) + 1

res = 1
for x, _ in sorted(counts.items(), key=lambda item: item[1], reverse=False)[:3]:
    res *= x

print(res)
