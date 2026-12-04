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
        for j_idx, j in enumerate(trees_in_line_i):
            # we try to make (i,j) the top left corner of a square ...
            # first, we need to find a top right corner (i,j2)
            for j2 in trees_in_line_i[(j_idx + 1) :]:
                square_size = j2 - j
                i2 = i + square_size
                # [(i,j); (i,j2)] is the top side of a square IFF (i2,j) and (i2,j2) are trees
                if i2 < map_size and grid_map[i2][j] and grid_map[i2][j2]:
                    squares_count += 1

    return squares_count


assert (res := solve("""
#...#
.....
.....
.....
#...#""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
.#..#
.....
.....
.#..#
.....""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
.....
.....
.##..
.##..
.....""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
#.###
.##.#
##.##
.#.#.
.##.#""".strip())) == 1, f"actual value was {res}"
assert (res := solve("""
#..#
.##.
.##.
#..#""".strip())) == 2, f"actual value was {res}"
assert (res := solve("""
#...#
.....
..#.#
.....
#.#.#""".strip())) == 2, f"actual value was {res}"
assert (res := solve("""
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""".strip())) == 2, f"actual value was {res}"
assert (res := solve("""
.##..
.##.#
.....
#.##.
..##.""".strip())) == 2, f"actual value was {res}"
assert (res := solve("""
#.#.#
.....
#.#.#
.....
#.#.#""".strip())) == 5, f"actual value was {res}"
assert (res := solve("""
#####
#####
#####
#####
#####""".strip())) == 30, f"actual value was {res}"


with open("input") as f:
    print(solve(f.read().strip()))
