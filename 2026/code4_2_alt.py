import itertools
from functools import cache
import sys

f = open('./input4.txt')
lines = f.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].replace('\n', '')

barcode = ''.join(lines)

unique_chars = list('roygbv')

# solution = None

# @cache
def check_solution(sequence):
    global barcode
    l = len(sequence)
    for i, letter in enumerate(list(barcode)):
        if letter == '?': continue # ? char can be anything
        if barcode[i] != sequence[i % l]: return False # If there's a mismatch, no solution
    # If all characters match, return True
    return True

def check_path_valid(sequence):
    global barcode
    for i, letter in enumerate(list(sequence)):
        if barcode[i] == '?': continue
        if barcode[i] != sequence[i]: return False
    return True


task_queue = ['r'] # queue of sequence inputs to process

def check_branch(sequence):
    global unique_chars

    print('-- ', len(sequence), sequence)
    # print(len(sequence))
    found_solution = check_solution(sequence)
    if found_solution:
        return sequence

    for c in unique_chars:
        path_valid = check_path_valid(sequence)
        if not path_valid: continue
        # Push new branches to queue
        task_queue.append(sequence + c)
        # check_branch(sequence + c)

    return None

    # Check next branch in queue
    # next = task_queue.pop()
    # check_branch(next)

    # path_valid = check_path_valid(sequence)

steps = 0
while True:
    steps += 1
    next = task_queue.pop(0)
    solution = check_branch(next)
    # print(task_queue)
    if solution:
        print('wooo', solution)
        break



# sys.setrecursionlimit(24000)
# check_branch('r')
# print('solution ', solution)

# 19998 - too high


# def is_not_wildcard(c):
#   return c != '?'


# def find_solution(unique_chars, barcode):
#     # Starting from the shortest option, try sequences until we get a solution
#     for sequence_length in range(len(unique_chars), len(barcode) + 1):
#         print(sequence_length)

#         # Recursively try options for each character; return early if no match
#         for c in unique_chars:
#             path_valid = check_path_valid(c, barcode)
#             if not path_valid: continue
#             # check_solution(c, barcode)


#         # for sequence in itertools.product(unique_chars, repeat=sequence_length):
#         #     is_solution = check_solution(sequence, barcode)
#         #     if is_solution:
#         #         print(barcode, ''.join(sequence))
#         #         return len(sequence)
#     print('NO SOLUTION', barcode, unique_chars)



# total_instructions = find_solution(list('roygbv'), barcode)

# for barcode in lines:
#     unique_chars = list(set(filter(is_not_wildcard, list(barcode))))

#     if (len(unique_chars) <= 1):
#         # Barcode only has 1 unique character (including ?)
#         total_instructions += 1
#         continue
    
#     total_instructions += find_solution(unique_chars, barcode)

# print(total_instructions)

# # 7987