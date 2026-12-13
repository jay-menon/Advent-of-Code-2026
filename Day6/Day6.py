# This code is part of the Advent of Code 2026 challenge.
# Day 6: Obscured Airfield

# ///////// CLEANING PUZZLE INPUT /////////
with open("Day6_input.txt") as raw_input:
     raw_cnxs = raw_input.readlines()
cnxs_str_list = [i.strip("\n") for i in raw_cnxs]

proc_cnxs_list = []
for cnx_str in cnxs_str_list:
     proc_cnx = []
     split_str = cnx_str.split("-")
     proc_cnx.append(int(split_str[0]))
     proc_cnx.append([int(i) for i in split_str[1].split(",")])
     proc_cnxs_list.append(proc_cnx)

# ////////////////// PART 1 //////////////////

def upd_dict(cnx_data, dict):
     key = cnx_data[0]
     vals = cnx_data[1]
     for val in vals:
          if key not in dict:
               dict[key] = [val]
          elif val not in dict[key]:
               dict[key].append(val)

          if val not in dict:
               dict[val] = [key]
          elif key not in dict[val]:
               dict[val].append(key)


class Node():
     def __init__(self, node_num, parent, pot_vals_set, pot_cnxs_dict):
          self.num = node_num
          self.parent = parent
          self.vals = pot_vals_set
          self.cnxs = pot_cnxs_dict

     def __repr__(self):
          return '<NODENUM %s: \nPOTVALS: %s\nCXNS: %s>\n' % (
               self.num, self.vals, self.cnxs)


def next_node_info(curr_node, next_node_num, **kwargs):
     if curr_node is None:
          next_parent = None
          next_vals_set = kwargs.get('vals', None)
     else:
          next_parent = curr_node
          next_vals_set = set(curr_node.cnxs)
     next_cnxs_dict = {}
     for i in next_vals_set:
          i_list = ALL_CNXS_DICT[i]
          for j in i_list:
               if j not in next_cnxs_dict:
                    next_cnxs_dict[j] = [i]
               elif i not in next_cnxs_dict[j]:
                    next_cnxs_dict[j].append(i)
     return Node(next_node_num, next_parent, next_vals_set, next_cnxs_dict)


def edge_finder(c1, c2, sq_dim):
     c1_idx = 0
     c2_idx = int(sq_dim-1)
     checker_idx = int(c2_idx/2)

     c1_node = next_node_info(None, c1_idx, vals=set([c1]))
     c2_node = next_node_info(None, c2_idx, vals=set([c2]))

     c1_list = [c1_node]
     c2_list = [c2_node]
     c1_prev_node = c1_node
     c2_prev_node = c2_node
     for i in range(checker_idx):
          c1_next_node = next_node_info(c1_prev_node, c1_prev_node.num + 1)
          c2_next_node = next_node_info(c2_prev_node, c2_prev_node.num - 1)
          c1_list.append(c1_next_node)
          c2_list.append(c2_next_node)
          c1_prev_node = c1_next_node
          c2_prev_node = c2_next_node

     common_val = c1_list[-1].vals & c2_list[-1].vals

     if not common_val:
          return None
     else:
          # retrace
          edge_list = [i for i in common_val]
          c1_id = edge_list[0]
          c2_id = edge_list[0]
          for i in range(1, checker_idx+1):
               node_idx = -1*i
               c1_node = c1_list[:-1][node_idx]
               c2_node = c2_list[:-1][node_idx]

               c1_id = c1_node.cnxs[c1_id][0]
               c2_id = c2_node.cnxs[c2_id][0]
               edge_list.insert(0, c1_id)
               edge_list.append(c2_id)
          return edge_list


def indv_cell_finder(grid_pos):
     (horz_num, vert_num) = (grid_pos[0], grid_pos[1])
     known_id_1 = GRID_DICT[(horz_num-1, vert_num)]
     known_id_2 = GRID_DICT[(horz_num, vert_num-1)]
     grid_id = [i for i in (set(ALL_CNXS_DICT[known_id_1]) & set(ALL_CNXS_DICT[known_id_2])) if i not in IDS_SEEN][0]
     return grid_id

# This dict implicitly states all known direct connections between every ID
ALL_CNXS_DICT = {}
for i in proc_cnxs_list:
     upd_dict(i, ALL_CNXS_DICT)

# This list contains all 4 corner IDs
corner_list = []
for i in ALL_CNXS_DICT:
     if len(ALL_CNXS_DICT[i]) == 2:
          corner_list.append(i)

# This is the dimension of the square grid
sq_dim = int(len(ALL_CNXS_DICT)**(1/2))

# Here, we find the IDs that go on the two edges our from one of the corner IDs
fixed_corner = corner_list[0]
IDS_SEEN = set()
GRID_DICT = {}
edge_num = 0
for id in corner_list[1:]:
     edge_list = edge_finder(fixed_corner, id, sq_dim)
     if edge_list and edge_num == 0:
          for i in range(len(edge_list)):
               GRID_DICT[(0, i)] = edge_list[i]
               IDS_SEEN.add(edge_list[i])
          edge_num += 1
     elif edge_list and edge_num == 1:
          for i in range(len(edge_list)):
               GRID_DICT[(i, 0)] = edge_list[i]
               IDS_SEEN.add(edge_list[i])

# Here we find the rest of the IDs diagonally enclosed between those two edges
for i in range(1, sq_dim):
     sum_num = i+1
     for j in range(1, sum_num):
          horz_num = j
          vert_num = sum_num - horz_num
          grid_id = indv_cell_finder((horz_num, vert_num))
          GRID_DICT[(horz_num, vert_num)] = grid_id
          IDS_SEEN.add(grid_id)

centre_idx = int((sq_dim-1)/2)
centre_id = GRID_DICT[(centre_idx, centre_idx)]
print("PART 1 /// Centre ID: " + str(centre_id))

# ////////////////// PART 2 //////////////////

#print("PART 2 /// : " + str())