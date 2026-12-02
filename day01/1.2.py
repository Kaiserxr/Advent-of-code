from pathlib import Path
from collections import Counter
with open(Path(__file__).parent / "input.txt") as f:
    numbers = [int(line) for line in f.read().splitlines()]
freq = Counter(numbers)
lowest = sorted(freq.items(), key = lambda x : x[1])
print(lowest[0][0] * lowest[1][0] * lowest[2][0])
