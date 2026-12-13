from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()

def merge(ranges):
    ranges.sort()
    out = []
    for lo, hi in ranges:
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out

def undo(ranges, content):
    # reverse the operation for a whole range at once
    if content[3] == "+":
        # acc = acc + X  ->  pre = post - X  (range just shifts)
        x = int(content[4])
        return [(lo - x, hi - x) for lo, hi in ranges]
    else:
        # acc = X - acc  ->  pre = X - post  (range flips, so lo and hi swap)
        x = int(content[2])
        return [(x - hi, x - lo) for lo, hi in ranges]

def keep_where(ranges, op, bound, want):
    # keep the part of each range where the condition is true (want=True) or false (want=False)
    out = []
    for lo, hi in ranges:
        if op == ">" and want:          # val > bound
            lo = max(lo, bound + 1)
        elif op == ">" and not want:    # val <= bound
            hi = min(hi, bound)
        elif op == "<" and want:        # val < bound
            hi = min(hi, bound - 1)
        else:                           # val >= bound
            lo = max(lo, bound)
        if lo <= hi:
            out.append((lo, hi))
    return out

curr = [(2026, 2026)]
for line in reversed(lines):
    content = line.split()
    if len(content) == 5:
        curr = merge(undo(curr, content))
    elif len(content) == 9:
        cond_op = content[-2]
        bound = int(content[-1])
        # pre_true: undo the operation, keep only values that satisfy the condition
        pre_true = keep_where(undo(curr, content), cond_op, bound, True)
        # pre_false: values that did NOT satisfy the condition stayed the same
        pre_false = keep_where(curr, cond_op, bound, False)
        curr = merge(pre_true + pre_false)

print(sum(hi - lo + 1 for lo, hi in curr))
