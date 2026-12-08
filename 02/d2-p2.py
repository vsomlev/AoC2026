from itertools import pairwise

# roygbv
lidx = ['r', 'o', 'y', 'g', 'b', 'v']

def dist(a, b):
    ia = lidx.index(a)
    ib = lidx.index(b)
    return ib-ia+6*(ib<=ia)

def calc(input):
    total = 0
    waypoints = list(input)
    prev = "r"

    for i in range(len(waypoints)):
        furthest = max(waypoints, key=lambda x: dist(prev, x))
        total += dist(prev, furthest)
        waypoints.remove(furthest)
        prev = furthest

    return total

input1 = "rybryb" # rrbbyy 32
input2 = "vrvbvg" # rvvvbg 33
input3 = "groovyyoyo" # 55
input4 = "roygbvroygbvroygbv" # 103
input_p1 = open("input-1.txt").read() # part 2 answer: 6079

print(calc(input_p1))