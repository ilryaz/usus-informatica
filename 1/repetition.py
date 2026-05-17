from itertools import permutations
print(*range(1, 9))
s = "256 145 58 25 1234678 15 58 357".split()
v = "АБ АД БД ВД ГД ГЖ ЖД ИЖ ИЕ ЕД ИД".split()

for p in permutations("АБВГДЕЖИ"):
    if all(str(p.index(a) + 1) in s[p.index(b)] for a, b in v):
        print(*p)