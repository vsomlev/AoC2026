
input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

input=open("input-p1.txt").read()

def _mid(a, b):
    x = (a[0]+b[0])//2
    y = (a[1]+b[1])//2
    return (x, y)

locs = {}

# parse the locations
for rule in input.splitlines():
    loc, rest = rule.split(" is ")
    if "is at" in rule:
        x, y = rest.replace("at ", "").split(",")
        x=int(x)
        y=int(y)
        locs[loc]=("@", x, y)
    elif "from" in rule:
        coords, _, relto = rest.split(" ")
        x, y = coords.split(",")
        x=int(x)
        y=int(y)
        locs[loc]=("rel", x, y, relto)
    elif "between" in rule:
        _, a, _, b = rest.split(" ")
        locs[loc]=("mid", a, b)

#for l,c in locs.items(): print(l, c)

def resolve(place, locs):
    # recursively resolves the tree starting at SHOVEL
    loc = locs[place]
    if loc[0]=="@":
        # absolute locations are the only leaves in the tree
        return (loc[1], loc[2])
    if loc[0]=="rel":
        other_place = loc[3]
        other_loc = resolve(other_place, locs)
        x = int(loc[1]) + int(other_loc[0])
        y = int(loc[2]) + int(other_loc[1])
        return (x, y)
    if loc[0]=="mid":
        other_loc_1 = resolve(loc[1], locs)
        other_loc_2 = resolve(loc[2], locs)
        return _mid(other_loc_1, other_loc_2)

shovel = resolve("SHOVEL", locs)
print(shovel, "expected 15684, 14878")
