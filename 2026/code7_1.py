f = open('./input7.txt')
lines = f.readlines()

navigation = {}
for l in lines:
    parts = l.replace('\n', '').split(' ')
    id = parts[0]
    if parts[2] == 'at':
        # Absolute position
        parts2 = parts[3].split(',')
        type = 'absolute'
        data = [int(parts2[0]), int(parts2[1])]
    elif parts[2] == 'between':
        # Between
        type = 'between'
        data = [parts[3], parts[5]]
    else:
        # Relative position
        parts2 = parts[2].split(',')
        type = 'relative'
        data = [int(parts2[0]), int(parts2[1]), parts[4]]

    # TODO: there can be multiple instructions per id, what to do about that?
    navigation[id] = { "type": type, "data": data }

# Starting at SHOVEL, recursively traverse tree to find coordinates
def get_position(id):
    global navigation
    nav = navigation[id]
    print(id)

    type = nav['type']
    data = nav['data']

    if type == 'absolute':
        return data
    if type == 'between':
        pos1 = get_position(data[0])
        pos2 = get_position(data[1])
        return [int((pos1[0] + pos2[0]) / 2), int((pos1[1] + pos2[1]) / 2)]
    if type == 'relative':
        pos1 = get_position(data[2])
        return [pos1[0] + data[0], pos1[1] + data[1]]

    # Shouldn't get here
    raise ValueError('Hold up cowboy')


shovel = get_position('SHOVEL')
print(shovel)