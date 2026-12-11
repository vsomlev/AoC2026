from itertools import combinations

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

test_solution = """F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J"""

CONNS = {'F': 'RD', '7': 'LD', 'L': 'UR', 'J': 'LU', '|': 'UD', '-': 'LR', '#':'#'}
PRETTY = {"lurd": '+', "urd":"⊢", "lud":"⊣", "lrd":"T", "lur":"⊥",
    "rd":'f', 'ld':'7', 'ur':'l', "lu":'j',
    "LR":"-", "UD":"|", "LD":"7", "RD":"F", "LU":"J", "UR":"L", "#":"#"}

def pretty_cell(cell):
    for k,v in PRETTY.items():
        if cell.lower()==k.lower():
            return v
    return cell

def pretty_matrix(m):
    for row in m:
        for cell in row:
            print(pretty_cell(cell), end=" ")
        print()

# BUILDING THE FIELD
mwidth = len(input.split("\n")[0])
mheight = len(input.split("\n"))
# add symbols for unresolved cells denoting the possible connections
m = [["lurd"]*mwidth for _ in range(mheight)] # +
lines = input.split("\n")
for row in m:
    row[0] = 'urd' # ⊢
    row[-1] = 'lud' # ⊣
m[0] = ['lrd']*mwidth # T
m[-1] = ['lur']*mwidth # ⊥
m[0][0]='rd'
m[mheight-1][0]='ur'
m[0][mwidth-1]='ld'
m[mheight-1][mwidth-1]='lu'
for x in range(mheight):
    for y in range(mwidth):
        c = lines[x][y]
        if c!='.':
            m[x][y] = CONNS[c]

OPP = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
DIRS = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

class Contradiction(Exception):
    pass

def upper(cell: str, letter: str):
    return cell.replace(letter.lower(), letter.upper())

def get_neib(m, x, y, dir):
    dx, dy = DIRS[dir]
    nx, ny = x+dx, y+dy
    if not (0<=nx<mheight and 0<=ny<mwidth): return None
    return m[nx][ny]

def get_all_neibs(m, x, y):
    return [m[nx,ny] for nx, ny in get_all_neib_coords(m, x, y)]

def get_all_neib_coords(m, x, y):
    for dx, dy in DIRS.values():
        nx, ny = x+dx, y+dy
        if 0<=nx<mheight and 0<=ny<mwidth:
            yield nx, ny

def update_required_from(m, x, y, dir):
    # if neighbour has required connection pointing towards this cell
    # cell's connection towards that neighbour is required too (capital letter)
    neib = get_neib(m, x, y, dir)
    if not neib: return
    if OPP[dir] in neib: # OPP is already upper
        # neighbour has a required connection but no corresponding in this cell
        if dir.lower() not in m[x][y].lower(): raise Contradiction
        m[x][y] = upper(m[x][y], dir)

def update_from_neib(m, x, y, dir):
    # if neighbour cant connect, remove that direction letter from this cell
    cell = m[x][y]
    neib = get_neib(m, x, y, dir)
    if not neib: return

    if OPP[dir].lower() not in neib.lower():
        # can't remove a capital letter (required connection):
        if dir in cell: raise Contradiction
        m[x][y] = cell.replace(dir.lower(), '')

def update_cell(m, x, y):
    cell_old = m[x][y]
    if m[x][y] in ('.','#'): return False
    # step 1: update required connections coming in from neighbours
    for dir in DIRS:
        update_required_from(m, x, y, dir)

    # step 2: remove impossible connections (neighbour has no connection)
    for dir in DIRS:
        update_from_neib(m, x, y, dir)

    cell = m[x][y]
    required = len([c for c in cell if c.isupper()])
    # too many required are too few letters (both cases), minimum 2 connections are needed
    if required>2 or len(cell)<2: raise Contradiction
    # step 3: resolve if possible
    # case 1: cell contains two upper case letters: cell is resolved with them
    if required==2:
        m[x][y] = "".join([c for c in cell if c.isupper()])
    # case 2: 1 upper case and 1 lower case ONLY: uppercase both and is resolved
    elif len(cell)==2:
        m[x][y] = cell.upper()
    # case else - remains unresolved for now

    return (cell_old!=m[x][y])

def propagate(m, todo):
    # fill a matrix until a contradiction is found
    # updates only cells in todo, the spreading out
    todo = set(todo)
    try:
        while todo:
            x, y = todo.pop()
            if update_cell(m, x, y):
                todo.update(get_all_neib_coords(m,x,y))
    except Contradiction:
        return False
    return True

def is_resolved(cell):
    return cell=='#' or cell==cell.upper()

def has_small_loop(m):
    traces = sum(1 for row in m for cell in row if cell!='#')
    seen = set()
    for x in range(mheight):
        for y in range(mwidth):
            if (x, y) in seen or m[x][y]=='#' or not is_resolved(m[x][y]):
                continue
            start = (x, y)
            dir = m[x][y][0]
            length = 0
            while True:
                seen.add((x, y))
                dx, dy = DIRS[dir]
                x, y = x+dx, y+dy
                length += 1
                if (x, y)==start:
                    # in case of a loop that's a solution, pretend there's no loop
                    # so that the check in the big while below finds it
                    return length!=traces
                if not is_resolved(m[x][y]):
                    break # not a loop
                dir = m[x][y].replace(OPP[dir], '')
            x, y = start
    return False

def possible_fills(cell):
    required = [c for c in cell if c.isupper()]

    result = []
    for pair in combinations(cell, 2):
        # find these 2 letter combos that have the required letter(s)
        has_required = all((c in pair) for c in required)
        if has_required:
            result.append("".join(pair).upper())
    return result

def find_unresolved_cell(m):
    # find an unresolved cell where we can branch for all possible fills
    for x in range(mheight):
        for y in range(mwidth):
            if is_resolved(m[x][y]):
                continue
            return (x,y)
    return None

all_cells = [(x, y) for x in range(mheight) for y in range(mwidth)]
# the stack contains a matrix,
# plus a list of coords to be checked (instead of always sweeping the whole matrix)
m_stack = [(m, all_cells)]
branches = 0
while m_stack:
    m, todo = m_stack.pop()
    if not propagate(m, todo): continue
    if has_small_loop(m):
        #print("small loop detected")
        continue
    if all(is_resolved(cell) for row in m for cell in row):
        break
    # find an unresolved cell and add all of its possible solutions onto the stack
    # since propagate above filled all obvious cells, only the amiguous ones are left
    x, y = find_unresolved_cell(m)
    poss_fills = possible_fills(m[x][y])
    for possible in poss_fills:
        branch = [row[:] for row in m] # copying a list of lists
        branch[x][y] = possible
        # will update only the branched cell and it's neighbours
        branch_todo = [(x, y), *get_all_neib_coords(branch, x,y)]
        m_stack.append((branch, branch_todo))
        branches += 1
    print("Added branches", len(poss_fills), "stack:", len(m_stack))
print("branches", branches)

# Price calculation from here on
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
#print("\nExpected:")
#print(test_solution)
#print("matches test solution:", result == test_solution)
#price = calc_price(result)
#print("Test: price:", price, "matches test price:", price == 2663193)

price = calc_price(result)
print("Part 2: price:", price, "matches expected price:", price == 8759181379)