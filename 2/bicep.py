print("x y z w F")
for x in 0, 1:
    for y in 0, 1:
        for z in 0, 1:
            for w in 0, 1:
                equation = ((x == (not y))) <= ((z <= (not w)) and (w <= y))
                if equation in (0, 1):
                    print(x, y, z, w, equation)