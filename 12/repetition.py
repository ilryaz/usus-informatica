from itertools import permutations

mx_sm = 0

perms = set(permutations("11111111112222"))
#11211211211211

for p in perms:
    n = "".join(p)
    while "11" in n:
        if "112" in n:
            n = n.replace("112", "6", 1)
        else:
            n = n.replace("11", "3", 1)
    cur_sm = sum(int(i) for i in n)
    if cur_sm > mx_sm:
        mx_sm = cur_sm

print(mx_sm)