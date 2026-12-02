f = open('./input2.txt')
instructions = list(f.readlines()[0].replace('\n', ''))

sequence = list('roygbvroygbv')
l = 6
l2 = 12

total_distance = 0
steps_completed = 0

for i in instructions:
    current_position = total_distance % l
    upcoming_sequence = sequence[current_position + 1 : l2]
    next_stop = instructions[steps_completed]
    distance = upcoming_sequence.index(next_stop) + 1

    total_distance += distance
    steps_completed += 1

    print('upcoming: ', upcoming_sequence, ' next_stop: ', next_stop, ' distance: ', distance)

print(total_distance)

# 3681