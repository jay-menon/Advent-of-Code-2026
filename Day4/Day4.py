# This code is part of the Advent of Code 2026 challenge.
# Day 4: Perilous Pier

# ///////// CLEANING PUZZLE INPUT /////////
with open("Day4_input.txt") as raw_input:
    raw_bc_list = raw_input.readlines()
bc_list = [i.strip("\n") for i in raw_bc_list]

# ////////////////// PART 1 //////////////////

#strategy
     # initial strategy
# find longest consectuive section in the string
# this forms basis for repeating command

# dealing with other letters
     # if there are any starting/terminating "?"s, we can forget about them as our repeating unit can wrap around
     # if the next pattern has any letters different to any in the pattern:
          # anything between our first pattern and next pattern will become a larger pattern
     # if the next pattern shares all the same letters with the first, we may be able to do better

# def pattern_finder(code):
#     lettered_code_list = code.split("?")
#     lettered_code_list.sort(key=lambda x:len(x), reverse=True)
#     basis = lettered_code_list[0]

def input_sorter(input):
     processed_input = input.strip("?")
     if not processed_input:
          output = 1
     else:
          output = processed_input
     return output

def sub_pattern_finder(p):
     sub_pattern_list = [p]
     for i in range(1, len(p)):
          test_p = p[:i]
          test_len = len(test_p)
          rest_p = p[i:]
          rest_len = len(rest_p)
          comp_group_num = int(rest_len/test_len)
          disallow = False
          for j in range(comp_group_num+1):
               start_idx = j*test_len
               if j != comp_group_num:
                    if rest_p[start_idx:start_idx+test_len] != test_p:
                         disallow = True
               else:
                    for n in range(len(rest_p[start_idx:])):
                         if rest_p[start_idx:][n] != test_p[n]:
                              disallow = True
               
          if disallow is True:
               continue
          else:
               sub_pattern_list.append(test_p)
     return sub_pattern_list

def find_all_patterns(bc):
     poss_vals = "roygbv"
     temp_list = [list(bc)]

     for i in range(bc.count("?")):
          new_temp_list = []
          for j in list(temp_list):

               # swap first ? with potential value
               for n in poss_vals:
                    sub_idx = j.index("?")
                    subbed_j = list(j)
                    subbed_j.insert(sub_idx, n)
                    subbed_j.pop(sub_idx+1)
                    new_temp_list.append(subbed_j)

          temp_list = new_temp_list
     return temp_list
                    
results_list = []
for bc in bc_list:
     output = input_sorter(bc)
     if type(output) == int:
          results_list.append(output)
     else:
          poss_patterns = find_all_patterns(output)
          smallest_pattern_list = []
          for pattern in poss_patterns:
               smallest_pattern_list += sub_pattern_finder(pattern)

          smallest_pattern = min(smallest_pattern_list, key=lambda x: len(x))
          results_list.append(len(smallest_pattern))

print("PART 1 /// Sum of lengths of smallest patterns: " + str(sum(results_list)))

# ////////////////// PART 2 //////////////////

print("PART 2 /// : " + str())