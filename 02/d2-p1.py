from itertools import pairwise

# roygbv
lidx = ['r', 'o', 'y', 'g', 'b', 'v']

def dist(ab):
    ia = lidx.index(ab[0])
    ib = lidx.index(ab[1])
    return ib-ia+6*(ib<=ia)

def calc(input):
    moves = pairwise("r"+input)
    return sum(map(dist, moves))

input1 = "obbvb" # 16
input2 = "roygbv" # 11
input3 = "vbgyor" # 30
input4 = "vvvvvv" # 35

input_p1 = open("input-1.txt").read() # part 1 answer: 3692

print(calc(input_p1))


