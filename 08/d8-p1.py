# seed, pwd start, pwd len
input_p1 = ("mrsnwqfb", 1631, 16)
input_test = ("abcde", 60, 8) # expected dceacbed

def calc(input):
    seed, pwd_start, pwd_len = input
    for i in range(1, pwd_start):
        slice = seed[(i-1):(i-1+i)]
        #print(i, "slice", slice) #, "seed", seed)
        slice = slice[::-1]
        seed += slice
    return seed[pwd_start-1:pwd_start-1+pwd_len]

res = calc(input_test)
print("Test", res, "expected dceacbed", (res=="dceacbed"))
res = calc(input_p1)
print("Part1", res, "expected swnsfqwnmbfqwrwn", (res=="swnsfqwnmbfqwrwn"))
