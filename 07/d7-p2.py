from itertools import combinations

exit("wrong idea, does not work")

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

def _pointing(a, b):
    """
    B is between A and C. this returns the coords of C
    A and B "point" towards C
    """
    dx = b[0]-a[0]
    dy = b[1]-a[1]
    cx = b[0]+dx
    cy = b[1]+dy
    return (cx, cy)

locs = {}
rev_locs = {}

# parse the locations
for rule in input.splitlines():
    place, rest = rule.split(" is ")
    if place not in locs:
        locs[place]=[]

    if "is at" in rule:
        x, y = rest.replace("at ", "").split(",")
        x=int(x)
        y=int(y)
        locs[place].append(("@", x, y))
    elif "from" in rule:
        coords, _, relto = rest.split(" ")
        x, y = coords.split(",")
        x=int(x)
        y=int(y)
        locs[place].append(("rel", x, y, relto))
        # the reverse rule
        if relto not in locs: locs[relto]=[]
        locs[relto].append(("rel", -x, -y, place))

    elif "between" in rule:
        _, a, _, b = rest.split(" ")
        locs[place].append(("mid", a, b))
        # reverse of between (a-loc-b)
        # point from "pointing", because A and B point at C
        if a not in locs: locs[a]=[]
        if b not in locs: locs[b]=[]
        locs[a].append(("point", b, place))
        locs[b].append(("point", a, place))

#for k,v in locs.items(): print(k,v)

def _find_alias(r1, r2):
    if r1[0]!=r2[0]: return None, None
    if r1[0]=='@' or r2[0]=='@': return None, None
    if r1[0]=='rel' and r1[1]==r2[1] and r1[2]==r2[2]:
        return r1[3], r2[3]
    if r1[0]=='mid':
        if r1[1]==r2[1] and r1[2]!=r2[2]:
           return r1[2], r2[2]
        if r1[1]!=r2[1] and r1[2]==r2[2]:
           return r1[1], r2[1]
    if r1[0]=='point':
        if r1[1]==r2[1] and r1[2]!=r2[2]:
            return r1[2], r2[2]
        if r1[1]!=r2[1] and r1[2]==r2[2]:
            return r1[1], r2[1]

    return None, None

# detect aliases
aliases = set()
for place, coords in locs.items():
    if len(coords)==1: continue
    for a,b in combinations(coords, 2):
        #print("COMBO", a,b)
        alias1, alias2 = _find_alias(a, b)
        if alias1 and alias2:
            aliases.add((alias1, alias2))

print("Found aliases", len(aliases))
print(aliases)
for a in aliases:
    alias1 = a[0]
    alias2 = a[1]
    if alias1 not in locs: locs[alias1]=[]
    if alias2 not in locs: locs[alias2]=[]
    locs[alias1].append(("alias", alias1, alias2))
    locs[alias2].append(("alias", alias2, alias1))

"""
X is actually TBMM
"""
#for k,v in locs.items(): print(k,v)
# locations with resolved coordinates
resolved = {}

# save the ones initially resolved
for k, v in locs.items():
    for loc in v:
        if loc[0]=="@":
           resolved[k] = (loc[1], loc[2])
for k in resolved: locs.pop(k)

print("initially resolved", len(resolved))

breaker = 0
while True:
    newly_resolved = set()
    for place, place_locs in locs.items():
        for loc in place_locs:
            if loc[0]=="rel":
                other_place = loc[3]
                if other_place in resolved:
                    other_loc = resolved[other_place]
                    x = loc[1] + other_loc[0]
                    y = loc[2] + other_loc[1]
                    resolved[place] = (x, y)
                    newly_resolved.add(place)
                    #print("resolved", place, resolved[place], "from", loc)
            if loc[0]=="mid":
                other_place_1 = loc[1]
                other_place_2 = loc[2]
                if other_place_1 in resolved and other_place_2 in resolved:
                    other_loc_1 = resolved[other_place_1]
                    other_loc_2 = resolved[other_place_2]
                    resolved[place] = _mid(other_loc_1, other_loc_2)
                    newly_resolved.add(place)
                    #print("resolved", place, resolved[place], "from", loc)
            if loc[0]=="point":
                other_place_1 = loc[1]
                other_place_2 = loc[2]
                if other_place_1 in resolved and other_place_2 in resolved:
                    other_loc_1 = resolved[other_place_1]
                    other_loc_2 = resolved[other_place_2]
                    resolved[place] = _pointing(other_loc_1, other_loc_2)
                    newly_resolved.add(place)
                    #print("resolved", place, resolved[place], "from", loc)
            if loc[0]=='alias':
                other_place = loc[2]
                if other_place in resolved:
                    other_loc = resolved[other_place]
                    resolved[place] = other_loc
                    newly_resolved.add(place)
                    #print("resolved", loc, "to", other_loc)

    for nr in newly_resolved:
        locs.pop(nr)
    if len(locs)==0:
        break
    breaker +=1
    print("currently resolved", len(resolved), "left", len(locs))
    if breaker==50000:
        print("-----------")
        #print(resolved)
        print("-----------")
        #print(locs)
        print("-----------")
        break
    if "TBMM" in resolved:
        # X is actually TBMM
        print("AY CARAMBA", resolved["TBMM"])
        break

#for k,v in resolved.items(): print(k,v)
print("finally resolved", len(resolved))
