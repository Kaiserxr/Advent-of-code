from collections import deque
import heapq
from pathlib import Path
import re
import math


def parse_input(text: str):
    pattern = re.compile(
        r'Room "(.)":\s*\n([A-Za-z0-9]+(?:\n[A-Za-z0-9]+)*)\s*\n\n([.#]+(?:\n[.#]+)*)'
    )
    rec, mun = {}, {}
    for name, rec_block, mun_block in pattern.findall(text):
        rec[name] = rec_block.strip().splitlines()
        mun[name] = mun_block.strip().splitlines()
    return rec, mun


def expand_recursive(grid: list[str], rec: dict[str, list[str]]) -> list[str]:
    n = len(grid)
    m = len(next(iter(rec.values())))
    out = []
    for r in range(n):
        for sr in range(m):
            out.append("".join(rec[grid[r][c]][sr] for c in range(n)))
    return out


def deploy_mundane(grid: list[str], mun: dict[str, list[str]]) -> list[str]:
    n = len(grid)
    m = len(next(iter(mun.values())))
    out = []
    for r in range(n):
        for sr in range(m):
            out.append("".join(mun[grid[r][c]][sr] for c in range(n)))
    return out


def bfs_left_to_right(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    q = deque()

    for r in range(rows):
        if grid[r][0] == ".":
            dist[r][0] = 0
            q.append((r, 0))

    while q:
        r, c = q.popleft()
        d = dist[r][c]
        if c == cols - 1:
            return d
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "." and dist[nr][nc] == -1:
                dist[nr][nc] = d + 1
                q.append((nr, nc))
    return -1


# Door order used everywhere below: 0 = left, 1 = right, 2 = up, 3 = down.
# Every room's doors sit in the middle of each wall.
def door_distances(grid: list[str]) -> list[list[int]]:
    """dist[a][b] = fewest steps from door a to door b inside one mundane room."""
    n = len(grid)
    h = n // 2
    doors = [(h, 0), (h, n - 1), (0, h), (n - 1, h)]
    result = []
    for start in doors:
        dist = {start: 0}
        q = deque([start])
        while q:
            r, c = q.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == "." and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
        result.append([dist.get(d, math.inf) for d in doors])
    return result


def neighbours(r, c, door, n):
    """Step through a door into the touching block next door (costs 1 step)."""
    if door == 0 and c > 0:
        return (r, c - 1, 1)
    if door == 1 and c < n - 1:
        return (r, c + 1, 0)
    if door == 2 and r > 0:
        return (r - 1, c, 3)
    if door == 3 and r < n - 1:
        return (r + 1, c, 2)
    return None


def dijkstra(template: list[str], dists: dict, starts, is_goal):
    """Shortest path over a template where each letter is a block whose
    door-to-door distances are in dists[letter]. Nodes are (row, col, door)."""
    n = len(template)
    best = {s: 0 for s in starts}
    heap = [(0, s) for s in starts]
    heapq.heapify(heap)
    while heap:
        d, (r, c, door) = heapq.heappop(heap)
        if d > best[(r, c, door)]:
            continue
        if is_goal(r, c, door):
            return d, best
        options = []
        # walk inside this block to one of its other doors
        m = dists[template[r][c]]
        for other in range(4):
            if other != door:
                options.append(((r, c, other), m[door][other]))
        # or step through the door into the next block
        nxt = neighbours(r, c, door, n)
        if nxt:
            options.append((nxt, 1))
        for node, w in options:
            if d + w < best.get(node, math.inf):
                best[node] = d + w
                heapq.heappush(heap, (d + w, node))
    return math.inf, best


def expand_distances(rec: dict, dists: dict) -> dict:
    """One recursive expansion: each room becomes a 19x19 grid of blocks we
    already know door distances for. Work out the door distances of the big block."""
    new = {}
    for name, template in rec.items():
        n = len(template)
        h = n // 2
        outer = [(h, 0, 0), (h, n - 1, 1), (0, h, 2), (n - 1, h, 3)]
        matrix = []
        for start in outer:
            _, best = dijkstra(template, dists, [start], lambda r, c, d: False)
            matrix.append([best.get(t, math.inf) for t in outer])
        new[name] = matrix
    return new


def main():
    raw = (Path(__file__).resolve().parent / "input.txt").read_text(encoding="utf-8")
    rec, mun = parse_input(raw)

    # Example check: after 0 recursive expansions from T's recursive template -> mundane map
    grid = rec["T"]
    print("0 expansions (mundane deployed) shortest path:", bfs_left_to_right(deploy_mundane(grid, mun)))

    # Never build the giant map. Instead, keep only the distances between the
    # 4 doors of each room type, and grow them one expansion at a time.
    dists = {name: door_distances(g) for name, g in mun.items()}
    for step in range(1, 9):
        dists = expand_distances(rec, dists)

    # Final map = T's template, where every letter is now an 8-times-expanded block.
    n = len(grid)
    starts = [(r, 0, 0) for r in range(n)]
    answer, _ = dijkstra(grid, dists, starts, lambda r, c, d: c == n - 1 and d == 1)
    print("8 expansions shortest path:", answer)


if __name__ == "__main__":
    main()
