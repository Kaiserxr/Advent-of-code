from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    grid = f.read().splitlines()

trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
tree_list = list(trees)
res = 0
for r1, c1 in tree_list:
    for r2, c2 in tree_list:
        if (r1, c1) == (r2, c2):
            continue
        
        dr = r2 - r1
        dc = c2 - c1

        p3 = (r1 - dc, c1 + dr)
        p4 = (r2 - dc, c2 + dr)
        
        if p3 in trees and p4 in trees:
            res += 1

print(res // 4)