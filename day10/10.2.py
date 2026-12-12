import heapq
import math
from collections import deque
from pathlib import Path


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
    shelter_set = set(shelters)
    dist_maps = precompute_shelter_distances(walls, shelters)
    inf = 10**9

    def done(robots):
        # every robot on a shelter, and no two on the same one
        return all(pos in shelter_set for pos in robots) and len(set(robots)) == len(shelters)

    def heuristic(robots):
        # One instruction moves each robot at most 1 step, so we need at least
        # as many instructions as the robot that is FARTHEST from a shelter.
        # (max instead of sum, because robots move at the same time now)
        worst = 0
        for pos in robots:
            best = min(d_map.get(pos, inf) for d_map in dist_maps)
            worst = max(worst, best)
        return worst

    def move_all(robots, dr, dc):
        # Broadcast: every robot tries the same move. A robot stays put if the
        # target is a wall or a cell another robot is in.
        occupied = set(robots)
        new_robots = []
        for r, c in robots:
            pos = (r + dr, c + dc)
            if pos in walls or pos in occupied:
                new_robots.append((r, c))
            else:
                new_robots.append(pos)
        return tuple(new_robots)

    # A*, same idea as part 1, but each state now has only 4 neighbours
    # (one per direction) instead of 4 per robot.
    heap = [(heuristic(start_robots), 0, start_robots)]
    best_g = {start_robots: 0}
    while heap:
        f, neg_g, robots = heapq.heappop(heap)
        g = -neg_g
        if done(robots):
            return g
        if g > best_g.get(robots, inf):
            continue
        next_g = g + 1
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            next_state = move_all(robots, dr, dc)
            if next_g < best_g.get(next_state, inf):
                best_g[next_state] = next_g
                heapq.heappush(heap, (next_g + heuristic(next_state), -next_g, next_state))

    raise ValueError("No solution found for region")


if __name__ == "__main__":
    input_path = Path(__file__).parent / "input.txt"
    raw_text = input_path.read_text(encoding="utf-8").strip()
    blocks = raw_text.split("\n\n")
    mazes = [parse_region(block) for block in blocks]
    region_steps = []
    for idx, (walls, robots, shelters) in enumerate(mazes, start=1):
        steps = solve_region(walls, robots, shelters)
        print(f"Region {idx}: {steps} instructions")
        region_steps.append(steps)
    print("Product:", math.prod(region_steps))
