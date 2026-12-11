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

input = open("input-p1.txt").read()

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
    # note: pretty print ignores lower case (uncertain connections)
    for k,v in PRETTY.items():
        if cell.lower()==k.lower():
            return v
    return cell

def pretty_matrix(m):
    mp = m.copy()
    dimx, dimy = mp.shape
    for x in range(dimx):
        for y in range(dimy):
            print(pretty_cell(mp[x,y]), end=" ")
        print()

# BUILDING THE FIELD
mwidth = len(input.split("\n")[0])
mheight = len(input.split("\n"))
# add symbols for unresolved cells denoting the possible connections
m = np.full((mheight, mwidth), "lurd") # +
lines = input.split("\n")
m[:, 0] = 'urd' # ⊢
m[:, -1] = 'lud' # ⊣
m[0, :] = 'lrd' # T
m[-1, :] = 'lur' # ⊥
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

def get_neib(m, x, y, dir):
    dimx, dimy = m.shape
    dx, dy = DIRS[dir]
    nx, ny = x+dx, y+dy
    if not (0<=nx<dimx and 0<=ny<dimy): return None
    return m[nx, ny]

def update_required_from(m, x, y, dir):
    # if neighbour has required connection pointing towards me
    # my connection towards that neighbour is required too (capital letter)
    neib = get_neib(m, x, y, dir)
    if not neib: return
    if OPP[dir] in neib: # OPP is already upper
        m[x,y] = upper(m[x,y], dir)

def update_from_neib(m, x, y, dir):
    # if neighbour cant connect, remove that direction letter from this cell
    cell = m[x,y]
    neib = get_neib(m, x, y, dir)
    if not neib: return

    if OPP[dir].lower() not in neib.lower():
        # neighbour does not point to cell
        m[x,y] = cell.replace(dir.lower(), '')


def update_cell(m, x, y):
    cell_old = m[x,y]
    if m[x,y] in ('.','#'): return False
    # step 1: update required connections coming in from neighbours
    for dir in DIRS:
        update_required_from(m, x, y, dir)

    # step 2: remove impossible connections (neighbour has no connection)
    for dir in DIRS:
        update_from_neib(m, x, y, dir)

    cell = m[x,y]
    # step 3: resolve if possible
    # case 1: cell contains two upper case letters: cell is resolved with them
    if len([c for c in cell if c.isupper()])==2:
        m[x,y] = "".join([c for c in cell if c.isupper()])
    # case 2: 1 upper case and 1 lower case ONLY: uppercase both and is resolved
    elif len(cell)==2:
        m[x,y] = cell.upper()
    # case else - remains unresolved for now

    return (cell_old!=m[x,y])


round_counter = 0
while True:
    updated_cells_this_round = 0
    for x in range(mheight):
        for y in range(mwidth):
            if update_cell(m, x, y):
                updated_cells_this_round += 1

    round_counter += 1
    print("round", round_counter, "updated", updated_cells_this_round)
    if updated_cells_this_round==0: break

pretty_matrix(m)

TILES = {v: k for k, v in CONNS.items()}
PRINT_TIME = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def to_tiles(m):
    return "\n".join("".join(TILES.get(cell.upper(), '.') for cell in row) for row in m)

def calc_price(tiles):
    price = 0
    for x, row in enumerate(tiles.split("\n")):
        for y, c in enumerate(row):
            if c in PRINT_TIME:
                price += PRINT_TIME[c] * (1 + x + 1000*y)
    return price

result = to_tiles(m)
#print("\nSolution:")
#print(result)
#print("matches test solution:", result == test_solution)
#print("Test: price:", price, "matches test price:", price == test_price)

price = calc_price(result)
print("Part 1: price:", price, "matches expected price:", price == 7917708420)