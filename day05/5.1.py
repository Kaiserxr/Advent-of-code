from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    buttons = [b[1:-1] for b in f.read().split()]

def press(val, btn):
    if btn == "oct":
        return int(oct(val)[2:])
    elif btn == "bksp":
        return val // 10
    elif btn.startswith("*"):
        return val * int(btn[1:])
    elif btn.startswith("/"):
        return val // int(btn[1:])
    elif "->" in btn:
        a, b = btn.split("->")
        return int(str(val).replace(a, b))
    else:  # [A] append
        return int(str(val) + btn) if val != 0 else int(btn)

reachable = {0}
frontier = {0}

for _ in range(3):
    next_frontier = set()
    for val in frontier:
        for btn in buttons:
            next_frontier.add(press(val, btn))
    reachable |= next_frontier
    frontier = next_frontier

print(sum(reachable))