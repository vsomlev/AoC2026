from itertools import batched

"""
rgbrgbrgbr  rgb     3
?rv         vr      2
o??v???y    ovyvo   5
??bg?v??    bvbg    4
??b?????    b       1
???         r       1
SUM                 16
"""

def flatten_into_pattern(rows, fold_dim):
    # find the unique symbols in each column of the rows
    # if found, return the list of symbols that satisfy each column
    # which is the pattern that satisfies the un-folded input
    pattern = []
    for i in range(fold_dim):
        column_set = list({x[i] for x in rows})
        if len(column_set)==1:
            pattern.append(column_set[0])
        elif len(column_set)==2 and "?" in column_set:
            column_set.remove("?")
            pattern.append(column_set[0])
        else: return None # too many symbols in column -> not valid
    return "".join(pattern)

def find_pattern(input):
    for fold_dim in range(1, len(input)+1):
        # fold the input into rows of length fold_dim, padded with ? into a rectangle
        rows = []
        for row in batched(input, fold_dim):
            rows.append("".join(row).ljust(fold_dim, "?"))
        pattern = flatten_into_pattern(rows, fold_dim)
        if pattern:
            return len(pattern)
    return 0

inputs = open("input-P1.txt").read().splitlines()
res = sum(map(find_pattern, inputs))
#res = find_slice("o??v???y")
print("RESULT", res, "expected: 8117")
