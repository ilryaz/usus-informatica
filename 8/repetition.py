from itertools import permutations

counter = 0

for p in permutations("0123456789", 6):
    if p[0] == "0":
        continue
    if int("".join(p)) % 5 == 0:
        for i in range(1, len(p)):
            if int(p[i - 1]) % 2 == int(p[i]) % 2:
                break
        else:
            counter += 1

print(counter)