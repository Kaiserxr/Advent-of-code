from collections import defaultdict, deque
from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()

offsets_from = defaultdict(list)   # X -> list of (Y, dx, dy)
between_by_parent = defaultdict(list)  # X or Y -> list of (Z, X, Y)
known = {}

for line in lines:
    parts = line.split()
    if not parts:
        continue
    if parts[2] == "at":
        name = parts[0]
        x, y = map(int, parts[-1].split(","))
        known[name] = (x, y)
    elif parts[2] == "between":
        # Z is between X and Y
        z, x, y = parts[0], parts[3], parts[5]
        between_by_parent[x].append((z, x, y))
        between_by_parent[y].append((z, x, y))
    else:
        # Y is dx,dy from X
        y = parts[0]
        dx, dy = map(int, parts[2].split(","))
        x = parts[-1]
        offsets_from[x].append((y, dx, dy))

queue = deque(known.keys())

while queue:
    curr = queue.popleft()
    cx, cy = known[curr]

    for target, dx, dy in offsets_from[curr]:
        if target not in known:
            known[target] = (cx + dx, cy + dy)
            queue.append(target)

    for z, x, y in between_by_parent[curr]:
        if z not in known and x in known and y in known:
            x1, y1 = known[x]
            x2, y2 = known[y]
            assert (x1 + x2) % 2 == 0 and (y1 + y2) % 2 == 0, f"Odd midpoint for {z}"
            known[z] = ((x1 + x2) // 2, (y1 + y2) // 2)
            queue.append(z)

print(f"{known['SHOVEL'][0]},{known['SHOVEL'][1]}")