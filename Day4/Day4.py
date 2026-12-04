# This code is part of the Advent of Code 2026 challenge.
# Day 4: Perilous Pier

# ///////// CLEANING PUZZLE INPUT /////////
with open("Day4_input.txt") as raw_input:
    raw_bc_list = raw_input.readlines()
bc_list = [i.strip("\n") for i in raw_bc_list]

# ////////////////// PART 1 //////////////////

#strategy
     # initial strategy
#find longest consectuive section in the string
# this forms basis for repeating command

def pattern_finder(code):
    lettered_code_list = code.split("?")
    lettered_code_list.sort(key=lambda x:len(x), reverse=True)
    basis = lettered_code_list[0]

print(bc_list[0])
pattern_finder(bc_list[0])
print("PART 1 /// : " + str())

# ////////////////// PART 2 //////////////////

print("PART 2 /// : " + str())