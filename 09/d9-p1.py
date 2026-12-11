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

CONNS = {'F': 'RD', '7': 'LD', 'L': 'UR', 'J': 'LU', '|': 'UD', '-': 'LR', '#':'#'}
PRETTY = {"lurd": '+', "urd":"⊢", "lud":"⊣", "lrd":"T", "lur":"⊥",
    "rd":'f', 'ld':'7', 'ur':'l', "lu":'j',
    "LR":"-", "UD":"|", "LD":"7", "RD":"F", "LU":"J", "UR":"L", "#":"#"}

def pretty_cell(cell):
    return PRETTY.get(cell, cell)

def pretty_matrix(m):
    mp = m.copy()
    dimx, dimy = mp.shape
    for x in range(dimx):
        for y in range(dimy):
            print(pretty_cell(mp[x,y]), end=" ")
        print()

def print_cell_and_neibs(m, x, y):
    rows, cols = m.shape
    nabove = pretty_cell(m[x-1,y]) if x-1>=0 else " "
    nbelow = pretty_cell(m[x+1,y]) if x+1<rows else " "
    nleft = pretty_cell(m[x,y-1]) if y-1>=0 else " "
    nright = pretty_cell(m[x,y+1]) if y+1<cols else " "
    print(" ", nabove, " ")
    print(nleft, pretty_cell(m[x,y]), nright)
    print(" ", nbelow, " ")

# BUILDING THE FIELD
mwidth = len(input.split("\n")[0])
mheight = len(input.split("\n"))
# add temporary symbols for unresolved cells denoting the possible connections
# rotated Ts on the edges, + in inner cells.
m = np.full((mheight, mwidth), "lurd") # +
lines = input.split("\n")
m[:, 0] = 'urd' # ⊢
m[:, -1] = 'lud' # ⊣
m[0, :] = 'lrd' # T
m[-1, :] = 'lur' # ⊥
# the corners
m[0,0]='rd'
m[mheight-1,0]='ur'
m[0, mwidth-1]='ld'
m[mheight-1, mwidth-1]='lu'
for x in range(mheight):
    for y in range(mwidth):
        c = lines[x][y]
        if c!='.':
            m[x,y] = CONNS[c]
pretty_matrix(m)

OPP = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
DIRS = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

def upper(cell: str, letter: str):
    return cell.replace(letter.lower(), letter.upper())

def update_required_from(m, x, y, dir):
    # if neighbour has required connection pointing towards me
    # my connection towards that neighbour is required too (capital letter)
    dimx, dimy = m.shape
    dx, dy = DIRS[dir]
    nx, ny = x+dx, y+dy
    if not (0<=nx<dimx and 0<=ny<dimy):
        return False
    neib = m[nx, ny]
    if OPP[dir] in neib:
        cell = upper(m[x,y], dir)
        m[x,y] = cell

def update_from_neib(m, x, y, dir):
    # a '.' or '#' neighbour must count as "can't connect".
    # Don't remove the letter if it's uppercase in this cell,
    # because that would be another contradiction.
    return

def update_cell(m, x, y):
    cell_old = m[x,y]
    if m[x,y] in ('.','#'): return False
    # step 1: update required connections
    # check neighbours for uppercases pointing towards cell
    # if existing, update this cell's opposite direction to upper case
    for dir in DIRS:
        update_required_from(m, x, y, dir)

    # step 2:
    # for each neighbour:
    # if neighbour cant connect, remove that direction letter from this cell
    for dir in DIRS:
        update_from_neib(m, x, y, dir)

    cell = m[x,y]
    # step 3: resolve possible
    # case 1: len < 2: cell is empty.
    if len(cell)<2:
        m[x,y]='.'
    # case 2: two upper case letters: cell is resolved with them
    elif len([c for c in cell if c.isupper()])==2:
        m[x,y] = "".join([c for c in cell if c.isupper()])
    # case 3: 1 upper case and 1 lower case ONLY: uppercase both and is resolved
    elif len(cell)==2 and cell!=cell.upper() and cell!=cell.lower():
        m[x,y] = cell.upper()
    # case else - unresolved

    return (cell_old!=m[x,y])


round_counter = 0
while True:
    updated_cells_this_round = 0
    for x in range(mheight):
        for y in range(mwidth):
            #if m[x,y] in "F7LJ|#-": continue
            if update_cell(m, x, y):
                updated_cells_this_round += 1

    round_counter += 1
    print("round", round_counter, "updated", updated_cells_this_round)
    #for debug
    break
    if updated_cells_this_round==0: break

pretty_matrix(m)
