from itertools import product


myset = set()

for s in product('0123', repeat=3):
    if int(s[0]) + int(s[2]) > int(s[1]) and s[0] != "0":
        myset.add(s)

print(len(myset))
print(myset)