from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    grid = f.read().splitlines()

rows = len(grid)
cols = len(grid[0])

def is_square(r1, c1, r2, c2):

    return (
        grid[r1][c1] == "#" and
        grid[r2][c2] == "#" and
        grid[r1][c2] == "#" and
        grid[r2][c1] == "#"
    )

res = 0
for r in range(rows - 1):
    for c in range(cols - 1):
        if grid[r][c] != "#":
            continue
        for n in range(1, min(rows - r, cols - c)):
            if is_square(r, c, r + n, c + n):
                res += 1

print(res)
