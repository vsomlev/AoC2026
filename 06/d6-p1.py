from math import sqrt
import numpy as np

inputs = open("input-p1.txt").read().splitlines()

# Parse and store all the connections (both directions)
conns = {}
for line in inputs:
    a, bs = line.split("-")
    bs = bs.split(",")
    a = int(a)
    if a not in conns: conns[a] = []
    for b in bs:
        b = int(b)
        if b not in conns: conns[b] = []
        conns[a].append(b)
        conns[b].append(a)

# build the "empty" matrix
dim = int(sqrt(len(conns.keys())))
m = np.full((dim, dim), -4)
# mark the number of neighbours for each cell
# corners have 2, edge 3, inner have 4
# use negative numbers to distinguish from actually filled cells
m[[0, -1], :] = -3
m[:, [0, -1]] = -3
m[0, 0] = -2
m[0, -1] = -2
m[-1, 0] = -2
m[-1, -1] = -2

def rem(conns, a, b):
    # removes a->b and b->a from the connections
    conns[a].remove(b)
    conns[b].remove(a)

def get_filled_neibs(m, x, y):
    # returns a list of already placed neighbours (can be empty)
    dim=m.shape[0]
    neibs = []
    if y-1>=0: neibs.append(m[x, y-1]) # above
    if y+1<dim: neibs.append(m[x, y+1]) # below
    if x-1>=0: neibs.append(m[x-1, y]) # left
    if x+1<dim: neibs.append(m[x+1, y]) # right
    neibs = [x for x in neibs if x>0] # negatives are just markers
    return neibs

def find_by_needed(conns, neibs, neibs_count):
    """
    finds the numbers that have the amount of connections neibs_count
    and those connections include the given 'neibs'
    """
    found = []
    for k, v in conns.items():
        has_conn_count = (len(v)==neibs_count)
        has_needed_neibs = set(neibs).issubset(set(v))
        if has_conn_count and has_needed_neibs:
            found.append(k)
    return found

for x in range(dim):
    for y in range(dim):
        neibs_needed_count = abs(m[x, y])
        neibs = get_filled_neibs(m, x, y)
        # find all numbers that have the needed amount of neighbours
        # and those neighbours include the already filled (neibs)
        candidates = find_by_needed(conns, neibs, neibs_needed_count)
        selected = candidates[0]
        m[x, y] = selected
        # remove all connections that were used up
        # (between already placed nebs and the newly placed cell)
        for neib in neibs: rem(conns, neib, selected)


print(m)
middle = dim//2
print("Part 1:", m[middle, middle])

### Part 2 (coords of L2026?)
# known lights coords
L1 = (47, 30)
L2 = (29, 59)
L3 = (56, 35)

def coords(mat, num):
    for x in range(dim):
        for y in range(dim):
            if mat[x,y]==num:
                return x,y
    return 0,0 # unreachable

def is_target_matrix(mat):
    x1, y1 = coords(mat, 1)
    # offset from 0,0 is based on L1
    offset_x = L1[0] - x1
    offset_y = L1[1] - y1

    x2, y2 = coords(mat, 2)
    x2_correct = (x2+offset_x)==L2[0]
    y2_correct = (y2+offset_y)==L2[1]

    x3, y3 = coords(mat, 3)
    x3_correct = (x3+offset_x)==L3[0]
    y3_correct = (y3+offset_y)==L3[1]

    if x2_correct and y2_correct and x3_correct and y3_correct:
        # matrix with all 3 lights having fitting coords
        xt, yt = coords(mat, 2026)
        return xt+offset_x, yt+offset_y
    else:
        return None

for i in range(4):
    m = np.rot90(m)
    print("check", is_target_matrix(m))

m = np.fliplr(m)
for i in range(4):
    m = np.rot90(m)
    print("check", is_target_matrix(m))
