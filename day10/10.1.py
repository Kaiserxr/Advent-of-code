from collections import deque
import heapq
import math
from pathlib import Path
from functools import cache
def parse_region(block: str):
    walls = set()
    robots = []
    shelters = []
    for r, line in enumerate(block.splitlines()):
        for c, ch in enumerate(line):
            if ch == "#":
                walls.add((r, c))
            elif ch == "@":
                robots.append((r, c))
            elif ch == "S":
                shelters.append((r, c))
    return walls, tuple(robots), tuple(shelters)


def precompute_shelter_distances(walls, shelters):
    """Returns a list of dicts: dist_maps[shelter_idx][(r, c)] = shortest steps around walls."""
    dist_maps = []
    for sr, sc in shelters:
        dists = {(sr, sc): 0}
        q = deque([(sr, sc)])
        while q:
            r, c = q.popleft()
            d = dists[(r, c)] + 1
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                pos = (r + dr, c + dc)
                if pos not in walls and pos not in dists:
                    dists[pos] = d
                    q.append(pos)
        dist_maps.append(dists)
    return dist_maps


def solve_region(walls, start_robots, shelters) -> int:
    initial_state = tuple(sorted(start_robots))
    target_state = tuple(sorted(shelters))
    if initial_state == target_state:
        return 0

    k = len(initial_state)
    dist_maps = precompute_shelter_distances(walls, shelters)
    inf = 10**9
    @cache
    def heuristic(robots):
        # Exact 1-to-1 min-weight matching via bitmask DP when K is small (tightest bound)
        if k <= 8:
            dp = [inf] * (1 << k)
            dp[0] = 0
            for i, pos in enumerate(robots):
                new_dp = [inf] * (1 << k)
                for mask in range(1 << k):
                    if dp[mask] == inf:
                        continue
                    for s_idx in range(k):
                        if not (mask & (1 << s_idx)):
                            d = dist_maps[s_idx].get(pos, inf)
                            if d < inf:
                                nxt = mask | (1 << s_idx)
                                val = dp[mask] + d
                                if val < new_dp[nxt]:
                                    new_dp[nxt] = val
                dp = new_dp
            return dp[(1 << k) - 1]

        # Fast fallback for larger K: sum of distances to each robot's nearest shelter
        total = 0
        for pos in robots:
            best = inf
            for d_map in dist_maps:
                d = d_map.get(pos, inf)
                if d < best:
                    best = d
            if best == inf:
                return inf
            total += best
        return total

    start_h = heuristic(initial_state)
    if start_h >= inf:
        raise ValueError("No solution found for region")

    # Priority queue items: (f_score, -g_score, state)
    # -g so that on ties, states with MORE steps done come out first
    heap = [(start_h, 0, initial_state)]
    best_g = {initial_state: 0}

    while heap:
        f, neg_g, robots = heapq.heappop(heap)
        g = -neg_g

        if robots == target_state:
            return g

        # Skip stale entries if a shorter path to this state was already found
        if g > best_g.get(robots, inf):
            continue

        occupied = set(robots)
        next_g = g + 1

        for i, (r, c) in enumerate(robots):
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                pos = (r + dr, c + dc)
                if pos not in walls and pos not in occupied:
                    next_robots = list(robots)
                    next_robots[i] = pos
                    next_state = tuple(sorted(next_robots))

                    if next_g < best_g.get(next_state, inf):
                        h = heuristic(next_state)
                        if h < inf:
                            best_g[next_state] = next_g
                            heapq.heappush(heap, (next_g + h, -next_g, next_state))

    raise ValueError("No solution found for region")


if __name__ == "__main__":
    input_path = Path(__file__).parent / "input.txt"
    raw_text = input_path.read_text(encoding="utf-8").strip()
    blocks = raw_text.split("\n\n")
    mazes = [parse_region(block) for block in blocks]
    region_steps = [solve_region(walls, robots, shelters) for walls, robots, shelters in mazes]

    for idx, steps in enumerate(region_steps, start=1):
        print(f"Region {idx}: {steps} instructions")
    print("Product:", math.prod(region_steps))
