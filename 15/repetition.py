def f(x, y, A):
    return (x > A) or (y > x) or ((2 * y + x) < 110)

for A in range(1000):
    if all(f(x, y, A) for y in range(1000) for x in range(1000)):
        print(A)