from collections import deque
from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    grid = [list(line) for line in f.read().splitlines()]

r = len(grid)
c = len(grid[0])

TILE_DIRS = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
    ".": {(-1, 0), (1, 0), (0, -1), (0, 1)},
    "#": set(),
}

PIPE_MAP = {
    ((-1, 0), (1, 0)): "|",
    ((0, -1), (0, 1)): "-",
    ((0, 1), (1, 0)): "F",
    ((0, -1), (1, 0)): "7",
    ((-1, 0), (0, 1)): "L",
    ((-1, 0), (0, -1)): "J",
}

ALL_DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
adj = [[set() for _ in range(c)] for _ in range(r)]
queue = deque()

for i in range(r):
    for j in range(c):
        if grid[i][j] == "#":
            continue
        for dr, dc in TILE_DIRS[grid[i][j]]:
            ni, nj = i + dr, j + dc
            if 0 <= ni < r and 0 <= nj < c and (-dr, -dc) in TILE_DIRS[grid[ni][nj]]:
                adj[i][j].add((dr, dc))
        if grid[i][j] != ".":
            queue.append((i, j))

for i in range(r):
    for j in range(c):
        if grid[i][j] == ".":
            forced = {(dr, dc) for dr, dc in adj[i][j] if grid[i + dr][j + dc] != "."}
            if len(adj[i][j]) == 2 or len(forced) == 2:
                queue.append((i, j))

while queue:
    cx, cy = queue.popleft()
    nbr = adj[cx][cy]

    if grid[cx][cy] == ".":
        forced = {(dr, dc) for dr, dc in nbr if grid[cx + dr][cy + dc] != "."}
        if len(forced) == 2:
            nbr.intersection_update(forced)

    if len(nbr) == 2:
        if grid[cx][cy] == ".":
            pair = tuple(sorted(nbr))
            grid[cx][cy] = PIPE_MAP[pair]

        for dr, dc in ALL_DIRS:
            nx, ny = cx + dr, cy + dc
            if not (0 <= nx < r and 0 <= ny < c):
                continue

            if (dr, dc) in nbr:
                if grid[nx][ny] == ".":
                    queue.append((nx, ny))
            else:
                if (-dr, -dc) in adj[nx][ny]:
                    adj[nx][ny].remove((-dr, -dc))
                    if len(adj[nx][ny]) == 2:
                        queue.append((nx, ny))

times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

time = 0
for i in range(r):
    for j in range(c):
        if grid[i][j] in times:
            time += times[grid[i][j]] * (1 + i + 1000 * j)

print(time)
