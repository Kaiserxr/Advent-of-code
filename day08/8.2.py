from pathlib import Path
import math

with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1]) + 10**14
length = int(lines[2].split()[-1])
L0 = len(seed)

def get_char(idx):
    while idx >= L0:
        n = math.ceil((math.sqrt(8 * (idx - L0 + 1) + 1) - 1) / 2)
        write_start = L0 + (n - 1) * n // 2
        offset = idx - write_start
        idx = (2 * n - 2) - offset
    return seed[idx]

password = "".join(get_char(i) for i in range(start - 1, start - 1 + length))
print(password)