from pathlib import Path
from collections import defaultdict
from collections import deque
with open(Path(__file__).parent / "input.txt") as f:
    instructs = f.read().splitlines()
adj = defaultdict(set)
for instruct in instructs:
    node, neighbors = instruct.split("-")
    neighbors = neighbors.split(",")
    for neighbor in neighbors:
        adj[node].add(neighbor)
        adj[neighbor].add(node)

corner = next(node for node, nbrs in adj.items() if len(nbrs) == 2)
c1 = sorted(adj[corner])[0]
row = [corner, c1]
while len(adj[row[-1]]) == 3:
    nxt = next(nbr for nbr in adj[row[-1]] if nbr not in row and len(adj[nbr]) <= 3)
    row.append(nxt)
grid = [row]
placed = set(row)
while len(placed) < len(adj):
    new_row = []
    for node in grid[-1]:
        below = next(nbr for nbr in adj[node] if nbr not in placed)
        new_row.append(below)
    grid.append(new_row)
    placed.update(new_row)

raw_pos = {}
for y, r in enumerate(grid):
    for x, node in enumerate(r):
        raw_pos[node] = (x, y)

symmetries = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]

targets = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

for sym in symmetries:
    tx1, ty1 = sym(*raw_pos["1"])
    dx = targets["1"][0] - tx1
    dy = targets["1"][1] - ty1

    def transform(node, sym=sym, dx=dx, dy=dy):
        sx, sy = sym(*raw_pos[node])
        return (sx + dx, sy + dy)

    if transform("2") == targets["2"] and transform("3") == targets["3"]:
        ans_x, ans_y = transform("2026")
        print(f"{ans_x},{ans_y}")
        break
                

    