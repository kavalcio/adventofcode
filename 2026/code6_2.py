import math

f = open('./input6.txt')
lines = f.readlines()

# Starting from a corner, process entire grid in rows.
# For each cell, determine type (corner, edge, center).
# Look at all known neighbours. Find all of their connections that matches the cell type.
# Filter out ones that have already been placed in the grid.
# Take an intersection of these lists (find the connection that neighbours share)
# There should only be 1 option left.

connections = {}

for l in lines:
    number = l.split('-')[0]
    neighbours = l.split('-')[1].replace('\n','').split(',')
    
    if connections.get(number) == None:
        connections[number] = neighbours
    else:
        connections[number].extend(neighbours)

    for n in neighbours:
        if connections.get(n) == None:
            connections[n] = [number]
        else:
            connections[n].append(number)

width = int(math.sqrt(len(connections)))
# width = 3

# Record placements in 2d array and a dict of coordinates
grid = [[None for _ in range(width)] for _ in range(width)]
positions = {}

def check_cell_type_match(number, type):
    global connections
    neighbour_count = len(connections.get(number))
    if type == 'corner': return neighbour_count == 2
    if type == 'edge': return neighbour_count == 3
    if type == 'center': return neighbour_count == 4
    return True

# Parse grid
for i in range(width):
    for j in range(width):
        # Manually fill first cell with a corner
        if i == 0 and j == 0:
            corner = next(((k, v) for k, v in connections.items() if len(v) == 2), None)
            grid[i][j] = corner[0]
            positions[corner[0]] = [i,j]
            continue

        # Find all neighbours
        known_neighbours = []
        if i > 0:
            known_neighbours.append(grid[i - 1][j])
        if i < width - 1 :
            known_neighbours.append(grid[i + 1][j])
        if j > 0:
            known_neighbours.append(grid[i][j - 1])
        if j < width - 1:
            known_neighbours.append(grid[i][j + 1])
        known_neighbours = [x for x in known_neighbours if x != None]

        neighbour_connections = [connections[n] for n in known_neighbours]
        possible_connections = []

        # Find intersection of all neighbour connections
        if (len(neighbour_connections) > 0):
            possible_connections = neighbour_connections[0]
        if (len(neighbour_connections) > 1):
            possible_connections = list(set(neighbour_connections[0]).intersection(*neighbour_connections[1:]))

        # Filter out items that have already been placed
        possible_connections = [x for x in possible_connections if positions.get(x) == None]

        # Filter out items of the wrong cell type
        cell_type = None
        if (i == 0 or i == width - 1) and (j == 0 or j == width - 1):
            cell_type = 'corner'
        elif (i == 0 or i == width - 1) or (j == 0 or j == width - 1):
            cell_type = 'edge'
        else:
            cell_type = 'center'

        possible_connections = [x for x in possible_connections if check_cell_type_match(x, cell_type)]

        # If no results found, throw error
        if len(possible_connections) < 1:
            # print(grid)
            print('oops', i, j, 'known_neighbours:', known_neighbours, 'neighbour_connections:', neighbour_connections, 'possible_connections:', possible_connections)
            raise ValueError('Hold up cowboy')

        # Insert into grid
        grid[i][j] = possible_connections[0]
        positions[possible_connections[0]] = [i,j]

        # intersection = list(set(neighbour_connections[0]).intersection(*neighbour_connections[1:]))
        # print(i, j, possible_connections)


# 1 - 47, 30
# 2 - 29, 59
# 3 - 56, 35

rotations = 0
mirrored = False


# The grid can be rotated, mirrored, or shifted (not starting at 0,0)
# Try all variations, check for match
while rotations < 20:
    print(rotations, mirrored)

    p1 = [47, 30] # x,y
    p2 = [29, 59]
    p3 = [56, 35]

    if mirrored:
        p1 = [p1[1], p1[0]]
        p2 = [p2[1], p2[0]]
        p3 = [p3[1], p3[0]]

    for i in range(rotations):
        p1 = [p1[1], width - p1[0]]
        p2 = [p2[1], width - p2[0]]
        p3 = [p3[1], width - p3[0]]

    dx = positions['1'][0] - p1[0]
    dy = positions['1'][1] - p1[1]
    print(rotations, mirrored, positions['1'], ' - dx,dy:', dx, dy, ' - p2, p3:', positions['2'], positions['3'])

    if positions['2'] == [p2[0] + dx, p2[1] + dy] and positions['3'] == [p3[0] + dx, p3[1] + dy]:
        print('Found!', positions['2026'], [positions['2026'][0] - dx, positions['2026'][1] - dy])
        break
    if not mirrored:
        mirrored = True
    else:
        mirrored = False
        rotations += 1

# print(width)

# 1, 0
# 40, 1 --> x = width - y, y = x
# 39, 40
# 0, 39