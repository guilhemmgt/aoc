def solve(raw_map: str) -> int:
    grid_map = [[c == "#" for c in l] for l in raw_map.split("\n")]
    map_size = len(grid_map)  # the grid is always a square

    # for each line: the list of column indexes with a tree
    # (thats just a silly optimization)
    trees_in_lines = {
        i: [j for j, tree in enumerate(row) if tree] for i, row in enumerate(grid_map)
    }

    squares_count = 0

    for i in range(map_size):
        trees_in_line_i = trees_in_lines[i]
        for j in trees_in_line_i:
            # lets imagine its the same as part1, but the squares can be rotated clockwise...
            # note: this means that "left", "right", ... are kind of relative notions lol
            # we try to make (i,j) the top left corner of a square ...
            # first, we need to find a top right corner (i2,j2)
            # the square can be rotate clockwise, so (i2,j2) is in [i,map_size] x ]j,map_size]
            for i2 in range(i, map_size):
                for j2 in trees_in_lines[i2]:
                    if j2 <= j:
                        continue
                    # imagine that [(i,j); (i2,j2)] is the "top" side of a square
                    di = i2 - i
                    dj = j2 - j
                    i3 = i + dj  # bottom left
                    j3 = j - di
                    i4 = i2 + dj  # bottom right
                    j4 = j2 - di
                    if (
                        0 <= i3
                        and i3 < map_size
                        and 0 <= j3
                        and j3 < map_size
                        and grid_map[i3][j3]
                        and 0 <= i4
                        and i4 < map_size
                        and 0 <= j4
                        and j4 < map_size
                        and grid_map[i4][j4]
                    ):
                        squares_count += 1

    return squares_count


assert (res := solve("""
#...#
.....
.....
.....
#...#""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
.#...
....#
.....
#....
...#.""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
..#..
.....
#...#
.....
..#..""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
....#..
.......
#......
.......
......#
.......
..#....""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""".strip())) == 6, f"actual value was {res}"
assert (res := solve("""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""".strip())) == 6, f"actual value was {res}"
assert (res := solve("""
#.###
.##.#
##.##
.#.#.
.##.#""".strip())) == 5, f"actual value was {res}"
assert (res := solve("""
#######
#######
#######
#######
#######
#######
#######""".strip())) == 196, f"actual value was {res}"


with open("input") as f:
    print(solve(f.read().strip()))
