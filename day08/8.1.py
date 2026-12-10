from pathlib import Path
import math
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()
s = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])
# len(s) + 1 + ... + n > start + length - 1
# n * (n + 1)  > 2(start + length - 1 - len(s))
# 4 n * (n + 1) + 1 > 8 (start + length - 1 - len(s)) + 1
# n > (sqrt(8 (start + length - 1 - len(s)) + 1) - 1)/ 2
steps = math.ceil((math.sqrt(8 * (start + length - 1 - len(s)) + 1) - 1)/ 2)
for i in range(steps):
    s += s[i : 2 * i + 1][::-1]
print(s[start - 1: start - 1 + length])