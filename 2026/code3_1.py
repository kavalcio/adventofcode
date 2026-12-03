f = open('./input3.txt')
lines = f.readlines()

# Parse through entire list
# Every time we hit a tree (#), search entire grid below and to the right of its position for squares
    # Parse the rest of the column down
        # Every time we find a tree, we have a potential left edge. Check if it forms a square to the right
# (By only search below and to the right, we ensure squares dont get counted twice)

grid = []
for i, l in enumerate(lines):
    grid.append(list(l.replace('\n', '')))

height = len(grid)
width = len(grid[0])

squares = 0
for i in range(height):
    for j in range(width):
        if grid[i][j] == '.': continue
        # Top left corner found: parse rest of column down, checking for squares
        for k in range(1, height - i):
            if grid[i + k][j] == '.': continue
            # Bottom left corner found: check the other two corners
            # Check if index out of bounds
            if len(grid[i]) <= j + k: continue
            top_right = grid[i][j + k]
            bottom_right = grid[i + k][j + k]
            if top_right == '#' and bottom_right == '#':
                # Square found
                squares += 1
                # print('coords (x1, x2, y1, y2): ', j, ' ', j+k, ' ', i, ' ', i+k)

print(squares)

# 507 - too high
# 263 - too low
# 264
