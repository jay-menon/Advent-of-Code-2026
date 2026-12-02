# This code is part of the Advent of Code 2026 challenge.
# Day 1: Dusty Shed

# ///////// CLEANING PUZZLE INPUT /////////
with open("Day1_input.txt") as raw_input:
    raw_ids = raw_input.readlines()
ids_list = [int(id[:3]) for id in raw_ids]

# Count how many of each ID in the input
ids_dict = {}
for id in ids_list:
    if id not in ids_dict:
        ids_dict[id] = 0
    else:
        ids_dict[id] += 1
ids_freq_list = [[id, ids_dict[id]] for id in ids_dict]

# Order IDs by frequency
ids_freq_list.sort(key=lambda x: x[1])
high_freq_prod = ids_freq_list[-1][0] * ids_freq_list[-2][0] * ids_freq_list[-3][0]
print("PART 1 /// Product of 3 highest frequency IDs: " + str(high_freq_prod))

low_freq_prod = ids_freq_list[0][0] * ids_freq_list[1][0] * ids_freq_list[2][0]
print("PART 2 /// Product of 3 lowest frequency IDs: " + str(low_freq_prod))