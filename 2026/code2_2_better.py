f = open('./input2.txt')
instructions = list(f.readlines()[0].replace('\n', ''))

occurrences = {}
for i in instructions:
    if i in occurrences:
        occurrences[i] += 1
    else:
        occurrences[i] = 1

# Best moves in order - roygbv sequence shifted by one (because we start at r), then inverted
# Selecting moves in this order gives us the longest distance
hierarchy = list('rvbgyo')

l = 6 # sequence length
total_distance = 0

for h in hierarchy:
    n = occurrences.get(h) or 0
    total_distance += n * l # Add distance travelled when going through n occurrences of the letter
    total_distance -= 1 # Subtract one for the last occurrence where we step down to the next letter

total_distance += 1 # Add one because the last letter does not have a step down
    
print(total_distance)

# 5935