from collections import Counter

robot_program = ""

with open ("/Users/karthiknandula/Documents/GitHub/dsa/Advent of Code/day2_input.md", encoding="utf-8") as f:
    for char in f:
        robot_program += char

print(robot_program)

# Part 1
sequence = ['r', 'o', 'y', 'g', 'b', 'v']
current = 0

dist = 0

for char in robot_program:
    current += 1
    dist += 1

    while sequence[current % len(sequence)] != char:
        current += 1
        dist += 1

print(dist)

# Part 2
remaining = Counter(robot_program)
current, dist = 0, 0
rearranged = ""

for _ in range(len(robot_program)):
    # From highest dist to lowest whichever one we can find a remaining colour for...
    for step in range(6, 0, -1):
        colour = sequence[(current + step) % len(sequence)]
        if remaining[colour] > 0:
            break

    # Found a colour
    remaining[colour] -= 1
    current += step
    dist += step
    rearranged += colour

print(rearranged)
print(dist)

