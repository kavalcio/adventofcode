f = open('./input3.txt')
lines = f.readlines()

grid = []
for i, l in enumerate(lines):
    grid.append(list(l.replace('\n', '')))

height = len(grid)
width = len(grid[0])

trees = []

# Convert grid to 1d array of tree positions
for y in range(height):
    for x in range(width):
        if grid[y][x] == '#':
            trees.append([y, x])

found_squares = set([])

# Compare each tree to each other tree, check for square
# If square found, record it to avoid duplicates
for i in range(len(trees)):
    for j in range(len(trees)):
        if i == j: continue # tree can't form a square with itself

        yi, xi = trees[i]
        yj, xj = trees[j]
        
        dy = trees[i][0] - trees[j][0]
        dx = trees[i][1] - trees[j][1]

        # Attempt to find other corners
        try:
            c1 = trees.index([yi - dx, xi + dy])
        except ValueError:
            c1 = None
        try:
            c2 = trees.index([yj - dx, xj + dy])
        except ValueError:
            c2 = None

        if c1 != None and c2 != None:
            # Tree found, record it (in a Set, so there are no duplicates)
            tree_indices = ','.join(sorted(map(str, [i, j, c1, c2])))
            found_squares.add(tree_indices)

# print(found_squares)
print('result: ', len(found_squares))
