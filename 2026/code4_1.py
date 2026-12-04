import itertools

f = open('./input4.txt')
lines = f.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].replace('\n', '')

def check_solution(sequence, barcode):
    l = len(sequence)
    for i, letter in enumerate(list(barcode)):
        if letter == '?': continue # ? char can be anything
        if barcode[i] != sequence[i % l]: return False # If there's a mismatch, no solution
    # If all characters match, return True
    return True


def is_not_wildcard(c):
  return c != '?'

def find_solution(unique_chars, barcode):
    # Starting from the shortest option, try sequences until we get a solution
    for sequence_length in range(len(unique_chars), len(barcode) + 1):
        for sequence in itertools.product(unique_chars, repeat=sequence_length):
            is_solution = check_solution(sequence, barcode)
            if is_solution:
                print(barcode, ''.join(sequence))
                return len(sequence)
    print('NO SOLUTION', barcode, unique_chars)

total_instructions = 0

for barcode in lines:
    unique_chars = list(set(filter(is_not_wildcard, list(barcode))))

    if (len(unique_chars) <= 1):
        # Barcode only has 1 unique character (including ?)
        total_instructions += 1
        continue
    
    total_instructions += find_solution(unique_chars, barcode)

print(total_instructions)

# 7987