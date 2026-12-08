from functools import reduce
import math

input = open("input-1.txt").read().splitlines()

counter = {}

for line in input:
    if line not in counter:
        counter[line] = 0
    counter[line] += 1

items_sorted = sorted(counter.items(), key=lambda x: x[1], reverse=True)
# print(items_sorted)

most_found = [int(key) for key, value in items_sorted[:3]]
print("Answer 1:", math.prod(most_found)) # 687028804

least_found = [int(key) for key, value in items_sorted[-3:]]
print("Answer 2:", math.prod(least_found)) # 312967830