from collections import defaultdict, deque
from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()
adj = defaultdict(set)
between_rules = []
available = {}
def process(line):
    l = line.split()
    if l[2] == "at":
        a, b = map(int, l[-1].split(","))
        if l[0] not in available:
            available[l[0]] = (a, b)
    elif l[2] == "between":
        #DVSB is between JT and MWCQN
        between_rules.append((l[0], l[3], l[5]))
    else:
        #RNQ is +128,-118 from NPS
        a, b = map(int, l[2].split(","))
        adj[l[0]].add((l[-1], -a, -b))
        adj[l[-1]].add((l[0], a, b))
for line in lines:
    process(line)
involved_between = defaultdict(list)
for z, x, y in between_rules:
    involved_between[x].append((z, x, y))
    involved_between[y].append((z, x, y))
    involved_between[z].append((z, x, y))
queue = deque(available.keys())
while queue:
    node = queue.popleft()
    cx, cy = available[node]
    for neighbor, dx, dy in adj[node]:
        if neighbor not in available:
            available[neighbor] = (cx + dx, cy + dy)
            queue.append(neighbor)
    for z, x, y in involved_between[node]:
        if x in available and y in available and z not in available:
            x1, y1 = available[x]
            x2, y2 = available[y]
            available[z] = ((x1 + x2) // 2, (y1 + y2) // 2)
            queue.append(z)
        elif z in available and x in available and y not in available:
            x1, y1 = available[x]
            x2, y2 = available[z]
            available[y] = (2 * x2 - x1, 2 * y2 - y1)
            queue.append(y)
        elif z in available and y in available and x not in available:
            x1, y1 = available[y]
            x2, y2 = available[z]
            available[x] = (2 * x2 - x1, 2 * y2 - y1)
            queue.append(x)
print(available["SHOVEL"])
