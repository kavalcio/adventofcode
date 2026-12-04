# Start with sequence length l=1
# Sequence is barcode[0:l]
# Check if sequence could theoretically fit all other slice of l length
# If not, l+=1
# Repeat
# e.g. Sequence is r???, with l=4
# Divide barcode into sections of 4, check if every section is a theoretical match for the sequence

f = open('./input4.txt')
lines = f.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].replace('\n', '')

barcode = ''.join(lines)
barcode_length = len(barcode)

def check_potential_match(s1, s2):
    for i in range(len(s2)):
        if s1[i] == '?' or s2[i] == '?':
            continue
        if s1[i] != s2[i]: return False
    return True

sequence_length = 1
while sequence_length < barcode_length:
    sequence = barcode[0:sequence_length]
    sections = [barcode[i:i+sequence_length] for i in range(0, len(barcode), sequence_length)]
    # print(sections)

    possible_solution = True
    for s in sections:
        # print('s', s)
        match = check_potential_match(sequence, s)
        if not match:
            possible_solution = False
            break

    if (possible_solution):
        print('possible_solution', sequence_length)
        # break

    sequence_length += 1

# 1867
