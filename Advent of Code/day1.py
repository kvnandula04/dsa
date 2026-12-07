input_numbers = []

with open ("/Users/karthiknandula/Documents/GitHub/dsa/Advent of Code/day1_input.md", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        number = int(line)
        input_numbers.append(number)

unique_numbers = {}

for num in input_numbers:
    if num not in unique_numbers:
        unique_numbers[num] = 1
    else:
        unique_numbers[num] += 1

print(unique_numbers)

# Part 1
descending_list = sorted(unique_numbers.items(), key=lambda pair: pair[1], reverse=True)
print(descending_list)

max_three = descending_list[:3]
print(max_three)

output = 1
for num, count in max_three:
    output *= num

print(output)

# Part 2
min_three = descending_list[-3:]
print(min_three)

output = 1
for num, count in min_three:
    output *= num

print(output)