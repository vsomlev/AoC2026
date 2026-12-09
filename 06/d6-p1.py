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
#print("conns", conns)

# build the matrix
for k, v in conns.items():
    #print(k, "->", v)
    pass
#print("nums", len(conns.keys()))
dim = int(sqrt(len(conns.keys())))
#print("dim", dim)
# mark the number of neighbours for each cell
# corners have 2, edge 3, inner have 4
# use negative numbers to distinguish from actually filled cells
m = np.full((dim, dim), -4)
m[[0, -1], :] = -3
m[:, [0, -1]] = -3
m[0, 0] = -2
m[0, -1] = -2
m[-1, 0] = -2
m[-1, -1] = -2
#print("m init", m)
# end of matrix

def rem(conns, a, b):
    # removes a->b and b->a from the connections
    conns[a].remove(b)
    conns[b].remove(a)

def get_filled_neibs(m, x, y):
    # returns a list of already neighbours (can be empty)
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
    and those include the given 'neibs'
    """
    #print("needed count", neibs_count, "for neibs", neibs)
    found = []
    for k, v in conns.items():
        has_count = (len(v)==neibs_count)
        has_needed_neibs = set(neibs).issubset(set(v))
        if has_count and has_needed_neibs:
            found.append(k)
    #print("needed found", found)
    return found

for x in range(dim):
    for y in range(dim):
        #print("filling", x, y, m[x, y])
        neibs_needed_count = abs(m[x, y])
        neibs = get_filled_neibs(m, x, y)
        #print("neibs", neibs)
        # find all numbers that have the needed amount of neighbours
        # and those neighbours include the already filled (neibs)
        candidates = find_by_needed(conns, neibs, neibs_needed_count)
        selected = candidates[0]
        m[x, y] = selected
        # remove all connections that were used up (placed nebs and new one)
        for neib in neibs: rem(conns, neib, selected)


print(m)
middle = dim//2
print("center", m[middle, middle])
