# 1 square: 1-4
# 2 squares: 5-7
# 5 squares: 8
# 30 squares: 9

def pos_to_coords(field, pos, dim):
    return pos % dim, pos // dim

def coords_to_symbol(field, x, y, dim):
    pos = y*dim + x
    return field[pos]

def is_square(field, pos, side, dim):
    tl_x, tl_y = pos_to_coords(field, pos, dim)

    tr_x = tl_x + side
    tr_y = tl_y
    tr = coords_to_symbol(field, tr_x, tr_y, dim)

    bl_x = tl_x
    bl_y = tl_y + side
    bl = coords_to_symbol(field, bl_x, bl_y, dim)

    br_x = tl_x + side
    br_y = tl_y + side
    br = coords_to_symbol(field, br_x, br_y, dim)

    return (tr=='#' and bl=='#' and br=='#')

def find_squares(field, pos, dim):
    """
    finds the number of squares with the top-left corner at the specified position
    """
    if field[pos] != "#":
        return 0

    pos_x, pos_y = pos_to_coords(field, pos, dim)
    max_x = dim-pos_x
    max_y = dim-pos_y
    if max_x<2 or max_y<2: return False

    max_square_side = min(max_x, max_y)
    squares_found = 0
    for i in range(1, max_square_side):
        squares_found += is_square(field, pos, i, dim)
    return squares_found

field = open("input-P1.txt").read()
dim = len(field.splitlines())

field = field.replace("\n", "")
squares_count = 0
# could skip last row actually
for pos in range(len(field)):
    squares_count += find_squares(field, pos, dim)

print("RESULT", squares_count)