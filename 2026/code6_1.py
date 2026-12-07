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
        print(i, j, possible_connections)


mid = int((width - 1) / 2)
print(grid[mid][mid])

#  1655