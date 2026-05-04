from itertools import permutations

s = "256 15 4 356 1246 145".split()
v = "АБ АВ БГ БВ ГВ ГД ВД ДЕ".split()

print(*range(1, 8))

for p in permutations("АБВГДЕ"):
    if all(str(p.index(b) + 1) in s[p.index(a)] for a, b in v):
        print(p)