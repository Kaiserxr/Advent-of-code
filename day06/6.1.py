from pathlib import Path
from collections import defaultdict
import math
with open(Path(__file__).parent / "input.txt") as f:
    instructs = f.read().splitlines()
adj = defaultdict(set)
for instruct in instructs:
    node, neighbors = instruct.split("-")
    neighbors = neighbors.split(",")
    for neighbor in neighbors:
        adj[node].add(neighbor)
        adj[neighbor].add(node)
n = int(math.sqrt(len(adj)))
while len(adj) > 1:
    borders = [node for node, neighbors in adj.items() if len(neighbors) <= 3]
    for node in borders:
        for neighbor in adj[node]:
            adj[neighbor].discard(node)
        del adj[node]
print(next(iter(adj)))

    