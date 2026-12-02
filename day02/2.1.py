from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    string = f.read().strip()
#roygbv
path = "roygbv"
index = {}
for i in range(len(path)):
    index[path[i]] = i
prev = "r"
res = 0
for char in string:
    distance = index[char] - index[prev]
    if distance < 0:
        distance = distance + 6
    if distance == 0:
        distance = 6
    res += distance
    prev = char
print(res)
