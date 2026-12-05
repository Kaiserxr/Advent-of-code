from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()
res = 0

for line in lines:
    n = len(line)
    best = n
    for i in range(n - 1, 0, -1):
        valid = True
        copy = list(line)
        for j in range(i, n):
            if copy[j] == "?":
                continue
            if copy[j] != copy[j % i]:
                if copy[j % i] == "?":
                    copy[j % i] = copy[j]
                else:
                    valid = False
                    break
        if valid:
            best = i
    res += best
print(res)
        