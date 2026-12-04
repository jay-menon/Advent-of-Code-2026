# This code is part of the Advent of Code 2026 challenge.
# Day 3: Foggy Forest

# ///////// CLEANING PUZZLE INPUT /////////
with open("Day3_input.txt") as raw_input:
    raw_grid = raw_input.readlines()
GRID_LIST = [i.strip("\n") for i in raw_grid]

# ////////////////// PART 1 //////////////////

def point_finder(line, row_idx):
    point_list = []
    for col_idx in range(len(line)):
        if line[col_idx] == "#":
            point_list.append((row_idx, col_idx))
    return point_list

def horz_line_generator(point_list):
    line_list = []
    for i in range(len(point_list)):
        for j in range(i, len(point_list)):
            if i == j:
                continue
            else:
                line_list.append((point_list[0][0], (point_list[i][1], point_list[j][1])))
    return line_list

def line_compare(line_list1, line_list2):
    #rect_list = []
    square_list = []
    for i in line_list1:
        for j in line_list2:
            if i[1] == j[1]:
                oblong = ((i[0], j[0]), i[1])
                #rect_list.append(oblong)
                side_length1 = abs(oblong[0][0] - oblong[0][1])
                side_length2 = abs(oblong[1][0] - oblong[1][1])
                if side_length1 == side_length2:
                    square_list.append(oblong)
    return square_list

line_lists = []
square_list = []
for i in range(len(GRID_LIST)):
    point_list = point_finder(GRID_LIST[i], i)
    line_list1 = horz_line_generator(point_list)
    line_lists.append(line_list1)
    if len(line_lists[:-1]) > 0:
        for line_list2 in line_lists[:-1]:
            square_list += line_compare(line_list1, line_list2)

num_squares = len(square_list)
print("PART 1 /// Num non-diag squares: " + str(num_squares))

# ////////////////// PART 2 //////////////////

POINT_DICT = {}
for i in range(len(GRID_LIST)):
    POINT_DICT[i] = []
    for j in range(len(GRID_LIST[i])):
        if GRID_LIST[i][j] == "#":
            POINT_DICT[i].append(j)

def square_checker(point1, point2):
    square_list = []
    # P1 TO P2
    vec = (point1[0] - point2[0], point1[1] - point2[1])
    # FIND SQUARES
    for i in [-1, 1]:
        orth_vec = (-1*vec[1]*i, vec[0]*i)
        point3 = (point1[0] + orth_vec[0], point1[1] + orth_vec[1])
        point4 = (point2[0] + orth_vec[0], point2[1] + orth_vec[1])
        if point3[0] in POINT_DICT and point4[0] in POINT_DICT:
            if point3[1] in POINT_DICT[point3[0]] and point4[1] in POINT_DICT[point4[0]]:
                square = [point1, point2, point3, point4]
                square.sort(key=lambda x:(x[0], x[1]))
                square_list.append(tuple(square))
    return square_list
           
diag_squares = set()
for i in range(len(GRID_LIST)):
    if i in POINT_DICT:
        for j in POINT_DICT[i]:
            # i,j contains the point being compared to other points

            for m in range(i, len(GRID_LIST)):
                if m == i:
                    continue
                else:
                    if m in POINT_DICT:
                        for n in POINT_DICT[m]:
                            # m,n contains the point of comparison

                            square_list = square_checker((i,j), (m,n))
                            if square_list:
                                for square in square_list:
                                    diag_squares.add(square)

num_diag_squares = len(diag_squares)
print("PART 2 /// Total num squares: " + str(num_diag_squares))
