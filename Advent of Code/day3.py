with open("/Users/karthiknandula/Documents/GitHub/dsa/Advent of Code/day3_input.md", encoding="utf-8") as f:
    map = f.read().splitlines()

print(map)

# Part 1
TREE = "#"

map_width = len(map[0])
map_height = len(map)

offset = 1
square_count = 0

while offset <= map_width:
    for row in range(map_width):
        for col in range(map_height):
            # Assume this is the top left corner of the square
            current = map[row][col]

            # Skip if one of the corners will be out of bounds within the window we're looking at
            if row + offset >= map_height or col + offset >= map_width:
                continue

            # Check corners with offset
            if current == TREE and map[row][col + offset] == TREE and map[row + offset][col] == TREE and map[row + offset][col + offset] == TREE:
                square_count += 1

    offset += 1

print("Normal squares: ", square_count)

# Part 2
trees = [(row, col) for row in range(map_height) for col in range(map_width) if map[row][col] == TREE]
tree_set = set(trees)

rotated_square_count = 0

for position_p in trees:
    for position_q in trees:
        if position_p == position_q:
            continue

        p_row, p_col = position_p
        q_row, q_col = position_q

        # Get the diff (edge vector) between the 2 chosen positions
        diff_row, diff_col = q_row - p_row, q_col - p_col
        perpendicular_offset_row, perpendicular_offset_col = diff_col, -diff_row

        if (p_row + perpendicular_offset_row, p_col + perpendicular_offset_col) in tree_set and (q_row + perpendicular_offset_row, q_col + perpendicular_offset_col) in tree_set:
            rotated_square_count += 1

# Each square is found 4 times for each of the corners so we should divide the count by 4 to get actual number of squares.
rotated_square_count //= 4

print("Rotated squares: ", rotated_square_count)
