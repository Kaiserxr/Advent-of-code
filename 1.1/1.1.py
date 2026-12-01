from collections import Counter
with open("input.txt") as f:
    numbers = [int(line) for line in f.read().splitlines()]
freq = Counter(numbers)
highest = sorted(freq.items(), key=lambda x: x[1], reverse=True)
print(highest[0][0] * highest[1][0] * highest[2][0])