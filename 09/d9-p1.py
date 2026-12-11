import numpy as np

input = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

test_solution = """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""

test_price = 1853455

CONNS = {'F': 'rd', '7': 'ld', 'L': 'ur', 'J': 'ul', '|': 'ud', '-': 'lr', '.': ''}

def print_matrix(m):
    mp = m.copy()
    dimx, dimy = mp.shape
    for x in range(dimx):
        for y in range(dimy):
            cell = mp[x,y].replace("lurd","+").replace("urd","⊢").replace("uld","⊣").replace("lrd","T").replace("lru","⊥")
            print(cell, end=" ")
        print()

# BUILDING THE FIELD
mwidth = len(input.split("\n")[0])
mheight = len(input.split("\n"))
# add temporary symbols for unresolved cells denoting the possible connections
# rotated Ts on the edges, + in inner cells.
m = np.full((mheight, mwidth), "lurd") # +
m[:, 0] = 'urd' # ⊢
m[:, -1] = 'uld' # ⊣
m[0, :] = 'lrd' # T
m[-1, :] = 'lru' # ⊥
# the corners
m[0,0]='F'
m[mheight-1,0]='L'
m[0, mwidth-1]='7'
m[mheight-1, mwidth-1]='J'
lines = input.split("\n")
for x in range(mheight):
    for y in range(mwidth):
        if lines[x][y]!='.': m[x,y] = lines[x][y]
print_matrix(m)


def isset(m, x, y):
    return m[x, y] in "F7L|J-"

def print_cell_and_neibs(m, x, y):
    rows, cols = m.shape
    nabove = m[x-1,y] if x-1>=0 else "#"
    nbelow = m[x+1,y] if x+1<rows else "#"
    nleft = m[x,y-1] if y-1>=0 else "#"
    nright = m[x,y+1] if y+1<cols else "#"
    print(" ", nabove, " ")
    print(nleft, m[x,y], nright)
    print(" ", nbelow, " ")

def count_connected_neibs(m, x, y):
    # count how many connecting already-set neighbours the cell has
    rows, cols = m.shape
    set_neibs = 0
    if x-1>=0 and m[x-1,y] in "F7|": set_neibs+=1 # above
    if x+1<rows and m[x+1, y] in "L|J": set_neibs+=1 # below
    if y-1>=0 and m[x, y-1] in "FL-": set_neibs+=1 # left
    if y+1<cols and m[x, y+1] in "7J-": set_neibs+=1 # right

    return set_neibs

def update_cell(m, x, y):
    prev = m[x,y]
    rows, cols = m.shape
    #print_cell_and_neibs(m,x,y)

    s_above = (x-1>=0 and m[x-1,y] in "F7|")
    s_below = (x+1<rows and m[x+1,y] in "L|J")
    s_left = (y-1>=0 and m[x,y-1] in "FL-")
    s_right = (y+1<cols and m[x,y+1] in "7J-")
    if s_above and s_below: m[x,y]='|'
    if s_above and s_right: m[x,y]='L'
    if s_above and s_left: m[x,y]='J'
    if s_left and s_right: m[x,y]='-'
    if s_left and s_below: m[x,y]='7'
    if s_right and s_below: m[x,y]='F'
    print("setting", x,y, prev, "to", m[x,y])


round = 0
while True:
    updated_cells_this_round = 0
    for x in range(mheight):
        for y in range(mwidth):
            if m[x,y] in "F7LJ|#-": continue
            set_neibs = count_connected_neibs(m, x, y)
            if set_neibs==2:
                update_cell(m, x, y)
                updated_cells_this_round += 1
    round += 1
    print("round", round)
    if updated_cells_this_round==0: break

print_matrix(m)
