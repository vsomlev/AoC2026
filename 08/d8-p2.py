from math import isqrt

def slen(iter, seed_len):
    # string length at iteration
    return iter*(iter+1)//2 + seed_len

def first_longer_than(x, seed_len):
    # which iteration will create a string longer than x
    if x <= seed_len:
        return 0
    n = (isqrt(8 * (x - seed_len)) - 1) // 2
    while slen(n, seed_len) < x:
        n += 1
    return n

# seed, pwd start, pwd len
input_p1 = ("mrsnwqfb", 1631, 16)
input_test = ("abcde", 60, 8)

def calc(input):
    seed, pwd_start, pwd_len = input
    pwd_start += 100000000000000
    seed_len = len(seed)
    fut_iter = first_longer_than(pwd_start, seed_len)
    for i in range(1, pwd_start):
        slice = seed[(i-1):(i-1+i)]
        slice = slice[::-1]
        seed += slice
        if len(seed)>fut_iter*2:
            """
            At this length the string is long enough to contain the slice,
            that will be used for creating the target string length in the future.
            Now we need to calculate where within the current string is the
            password located.
            """
            offset = pwd_start - 1 - slen(fut_iter-1, seed_len)
            answer_end = 2*fut_iter - 2 - offset
            answer = seed[answer_end-pwd_len+1:answer_end+1]
            print("answer? (reversed?)", answer)

            return answer

res = calc(input_test)
print("Test", res, "expected edebcaac", (res=="edebcaac" or res[::-1]=="edebcaac"))
res = calc(input_p1)
print("Part2", res, "expected smbwqfsnrsmbfqnw", (res=="smbwqfsnrsmbfqnw" or res[::-1]=="smbwqfsnrsmbfqnw"))
