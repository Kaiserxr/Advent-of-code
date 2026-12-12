from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    lines = f.read().splitlines()
acc = 2026
for line in lines:
    content = line.split()
    if len(content) == 5:
        if content[3] == "+":
            acc += int(content[4])
        else:
            acc = int(content[2]) - acc
    elif len(content) == 9:
        valid = False
        if content[-2] == ">":
            if acc > int(content[-1]):
                valid = True
        elif content[-2] == "<":
            if acc < int(content[-1]):
                valid = True
        if valid:
            if content[3] == "+":
                acc += int(content[4])
            else:
                acc = int(content[2]) - acc
print(acc)
