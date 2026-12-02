f = open('./input2.txt')
instructions = list(f.readlines()[0].replace('\n', ''))

# Best moves in order - roygbv sequence shifted by one (because we start at r), then inverted
# Selecting moves in this order gives us the longest distance
hierarchy = list('rvbgyo')

occurrences = {}
for i in instructions:
    if i in occurrences:
        occurrences[i] += 1
    else:
        occurrences[i] = 1

optimized_instructions = []
for h in hierarchy:
    print(h, ' - ', occurrences.get(h))
    optimized_instructions.extend(list(h * (occurrences.get(h) or 0)))

print(len(optimized_instructions))

sequence = list('roygbvroygbv')
l = 6
l2 = 12

total_distance = 0
steps_completed = 0

for i in optimized_instructions:
    current_position = total_distance % l
    upcoming_sequence = sequence[current_position + 1 : l2]
    next_stop = optimized_instructions[steps_completed]
    distance = upcoming_sequence.index(next_stop) + 1

    total_distance += distance
    steps_completed += 1

    # print('upcoming: ', upcoming_sequence, ' next_stop: ', next_stop, ' distance: ', distance)

print(total_distance)

# 5905 - too low
# 5935