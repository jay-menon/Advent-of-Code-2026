# This code is part of the Advent of Code 2026 challenge.
# Day 2:

# ///////// CLEANING PUZZLE INPUT /////////
with open("Day2_input.txt") as raw_input:
    colour_str = raw_input.readlines()[0]

# ////////////////// PART 1 //////////////////

ORDER_STR = "roygbv"

COLOUR_DICT = {}
i = 0
for colour in ORDER_STR:
    COLOUR_DICT[colour] = i
    i += 1

def calc_distance(init_colour, next_colour):
    diff = COLOUR_DICT[next_colour] - COLOUR_DICT[init_colour]
    if diff <= 0:
        diff += 6
    return diff

init_colour = "r"
distance = 0
for colour in colour_str:
    next_colour = colour
    distance += calc_distance(init_colour, next_colour)
    init_colour = next_colour
print("PART 1 /// Sum distance: " + str(distance))

# ////////////////// PART 2 //////////////////

count_dict = {colour: colour_str.count(colour) for colour in ORDER_STR}
def max_dist_calc(count_dict, start_colour):

    # Find order of colours
    rev_order_str = list(reversed(ORDER_STR))
    rev_start_idx = rev_order_str.index(start_colour)
    order_list_pre_union = rev_order_str[rev_start_idx:] + rev_order_str[:rev_start_idx]
    order_list = [i for i in order_list_pre_union if count_dict[i] > 0 and i in order_list_pre_union]

    # Find sum distances from dictionary
    count_dict[start_colour] += 1
    multiplier = len(ORDER_STR)
    dist = 0
    for key in count_dict:
        if count_dict[key] > 0:
            freq = count_dict[key]
            dist += multiplier*(freq-1)

    # Find distances of junctions between diff colours
    for col in range(len(order_list)-1):
        dist += calc_distance(order_list[col], order_list[col+1])

    return dist

max_distance = max_dist_calc(count_dict, "r")
print("PART 2 /// Max distance: " + str(max_distance))