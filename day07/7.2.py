from collections import defaultdict, deque
from fractions import Fraction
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

# The loop above only places a name when one rule gives it directly.
# X can't be reached that way, so solve all rules together as equations,
# one coordinate at a time (0 = x, 1 = y).
def solve(dim):
    equations = []
    for node, pos in available.items():
        # node = known value
        equations.append(({node: 1}, pos[dim]))
    for node in adj:
        for neighbor, dx, dy in adj[node]:
            # neighbor - node = offset
            equations.append(({neighbor: 1, node: -1}, (dx, dy)[dim]))
    for z, x, y in between_rules:
        # 2z - x - y = 0
        coefs = defaultdict(int)
        coefs[z] += 2
        coefs[x] -= 1
        coefs[y] -= 1
        equations.append((coefs, 0))

    # Gaussian elimination: solved[name] = (coefs, value) means
    # name + (other unknowns) = value, with each name solved only once
    solved = {}
    for coefs, value in equations:
        coefs = {k: Fraction(v) for k, v in coefs.items() if v != 0}
        value = Fraction(value)
        # substitute names we already solved
        for name in list(coefs):
            if name in solved and name in coefs:
                c = coefs[name]
                for k, v in solved[name][0].items():
                    coefs[k] = coefs.get(k, 0) - c * v
                    if coefs[k] == 0:
                        del coefs[k]
                value -= c * solved[name][1]
        if not coefs:
            continue
        # make one name's coefficient 1
        pick = next(iter(coefs))
        c = coefs[pick]
        coefs = {k: v / c for k, v in coefs.items()}
        value /= c
        # remove pick from earlier solved equations
        for name, (s_coefs, s_value) in solved.items():
            if pick in s_coefs:
                m = s_coefs[pick]
                for k, v in coefs.items():
                    s_coefs[k] = s_coefs.get(k, 0) - m * v
                    if s_coefs[k] == 0:
                        del s_coefs[k]
                solved[name] = (s_coefs, s_value - m * value)
        solved[pick] = (coefs, value)
    return int(solved["X"][1])

if "X" not in available:
    available["X"] = (solve(0), solve(1))
print(available["X"])
