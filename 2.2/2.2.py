from pathlib import Path
from functools import cache
with open(Path(__file__).parent.parent/"2.1"/"input.txt") as f:
    string = f.read().strip()
#roygbv
path = "roygbv"
index = {}
for i in range(len(path)):
    index[path[i]] = i
freq = [0] * 6
for char in string:
    freq[index[char]] += 1
@cache
def distance(char1, char2):
    distance = index[char2] - index[char1]
    if distance < 0:
        distance = distance + 6
    if distance == 0:
        distance = 6
    return distance
i = 0
res = 0
result = []
curr_char = "r"
for _ in range(len(string)):
    max_distance = -1
    curr_max_index = -1
    for j in range(6):
        if freq[j] == 0:
            continue
        curr_distance = distance(curr_char, path[j])
        if curr_distance > max_distance:
            curr_max_index = j
            max_distance = curr_distance
    res += max_distance
    freq[curr_max_index] -= 1
    curr_char = path[curr_max_index]
    
print(res)
        
