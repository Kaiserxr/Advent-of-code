from collections import deque
from itertools import combinations
from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    initial_grid = [list(line) for line in f.read().splitlines()]

r = len(initial_grid)
c = len(initial_grid[0])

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
TOTAL_PIPES = sum(row.count("#") == 0 and 1 or (c - row.count("#")) for row in initial_grid)
TOTAL_PIPES = sum(1 for i in range(r) for j in range(c) if initial_grid[i][j] != "#")


def check_valid_and_loops(grid, adj):
    visited = set()
    for i in range(r):
        for j in range(c):
            if grid[i][j] == "#":
                continue
            if len(adj[i][j]) < 2:
                return False

            if grid[i][j] != "." and (i, j) not in visited:
                comp = set()
                q = deque([(i, j)])
                is_closed = True
                while q:
                    cx, cy = q.popleft()
                    if (cx, cy) in comp:
                        continue
                    comp.add((cx, cy))
                    for dr, dc in TILE_DIRS[grid[cx][cy]]:
                        nx, ny = cx + dr, cy + dc
                        if not (0 <= nx < r and 0 <= ny < c) or grid[nx][ny] == "#":
                            return False
                        if grid[nx][ny] == ".":
                            is_closed = False
                        elif (-dr, -dc) not in TILE_DIRS[grid[nx][ny]]:
                            return False
                        elif (nx, ny) not in comp:
                            q.append((nx, ny))
                visited.update(comp)
                if is_closed and len(comp) < TOTAL_PIPES:
                    return False
    return True


def propagate(grid, adj, queue):
    while queue:
        cx, cy = queue.popleft()
        nbr = adj[cx][cy]

        if grid[cx][cy] == ".":
            forced = {(dr, dc) for dr, dc in nbr if grid[cx + dr][cy + dc] != "."}
            if len(forced) > 2:
                return False
            if len(forced) == 2:
                nbr.intersection_update(forced)

        if len(nbr) < 2:
            return False

        if len(nbr) == 2:
            if grid[cx][cy] == ".":
                pair = tuple(sorted(nbr))
                grid[cx][cy] = PIPE_MAP[pair]

            for dr, dc in ALL_DIRS:
                nx, ny = cx + dr, cy + dc
                if not (0 <= nx < r and 0 <= ny < c) or grid[nx][ny] == "#":
                    continue
                if (dr, dc) in nbr:
                    if (-dr, -dc) not in adj[nx][ny]:
                        return False
                    if grid[nx][ny] == ".":
                        queue.append((nx, ny))
                else:
                    if (-dr, -dc) in adj[nx][ny]:
                        adj[nx][ny].remove((-dr, -dc))
                        if len(adj[nx][ny]) < 2:
                            return False
                        if len(adj[nx][ny]) == 2:
                            queue.append((nx, ny))

    return check_valid_and_loops(grid, adj)


def solve(grid, adj):
    best_cell = None
    best_len = 5
    for i in range(r):
        for j in range(c):
            if grid[i][j] == ".":
                opts = len(adj[i][j])
                if opts < best_len:
                    best_len = opts
                    best_cell = (i, j)

    if best_cell is None:
        return grid

    bx, by = best_cell
    for d1, d2 in combinations(sorted(adj[bx][by]), 2):
        new_grid = [row[:] for row in grid]
        new_adj = [[cell.copy() for cell in row] for row in adj]

        new_adj[bx][by] = {d1, d2}
        if propagate(new_grid, new_adj, deque([(bx, by)])):
            result = solve(new_grid, new_adj)
            if result is not None:
                return result

    return None


init_adj = [[set() for _ in range(c)] for _ in range(r)]
init_queue = deque()

for i in range(r):
    for j in range(c):
        if initial_grid[i][j] == "#":
            continue
        for dr, dc in TILE_DIRS[initial_grid[i][j]]:
            ni, nj = i + dr, j + dc
            if 0 <= ni < r and 0 <= nj < c and (-dr, -dc) in TILE_DIRS[initial_grid[ni][nj]]:
                init_adj[i][j].add((dr, dc))
        if initial_grid[i][j] != ".":
            init_queue.append((i, j))

for i in range(r):
    for j in range(c):
        if initial_grid[i][j] == ".":
            forced = {(dr, dc) for dr, dc in init_adj[i][j] if initial_grid[i + dr][j + dc] != "."}
            if len(init_adj[i][j]) == 2 or len(forced) == 2:
                init_queue.append((i, j))

propagate(initial_grid, init_adj, init_queue)
solved_grid = solve(initial_grid, init_adj)

times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

total_time = 0
for i in range(r):
    for j in range(c):
        if solved_grid[i][j] in times:
            total_time += times[solved_grid[i][j]] * (1 + i + 1000 * j)

print(total_time)
