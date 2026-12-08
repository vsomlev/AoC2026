# 1 square: 1-4
# 6 squares: 5-6
# 5 squares: 7
# 196 squares: 8

def pos_to_coords(field, pos, dim):
    return pos % dim, pos // dim

def coords_to_symbol(field, x, y, dim):
    if x < 0 or y < 0: return "."
    pos = y*dim + x
    if pos >= dim*dim: return "."
    return field[pos]

def is_rot_square(field, tl_pos, tr_pos, dim):
    if field[tr_pos] != "#": return False

    tl_x, tl_y = pos_to_coords(field, tl_pos, dim)
    tr_x, tr_y = pos_to_coords(field, tr_pos, dim)
    if tl_x >= tr_x: return False

    d_x = tr_x - tl_x
    d_y = tr_y - tl_y

    bl_x = tl_x - d_y
    bl_y = tl_y + d_x
    bl = coords_to_symbol(field, bl_x, bl_y, dim)

    br_x = bl_x + d_x
    br_y = bl_y + d_y
    br = coords_to_symbol(field, br_x, br_y, dim)

    return (bl=='#' and br=='#')

def find_squares(field, pos, dim):
    if field[pos] != "#":
        return 0

    squares_found = 0
    for tr_pos in range(pos, dim*dim):
        if is_rot_square(field, pos, tr_pos, dim):
            squares_found += 1

    return squares_found

field = open("input-P1.txt").read()
dim = len(field.splitlines())

field = field.replace("\n", "")
squares_count = 0
# could skip last row actually
for pos in range(len(field)):
    squares_count += find_squares(field, pos, dim)

print("RESULT", squares_count)