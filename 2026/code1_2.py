f = open('./input1.txt')
lines = f.readlines()

occurrences = {}

for l in lines:
    l = int(l.replace('\n', ''))
    if l in occurrences:
        occurrences[l] += 1
    else:
        occurrences[l] = 0

tuples = list(occurrences.items())
tuples.sort(key=lambda item: item[1], reverse=True)
count = len(tuples)

result = tuples[count - 1][0] * tuples[count - 2][0] * tuples[count - 3][0]

print(result)