def trans(n):
    r1 = n % 3
    m = (n << 2) | r1
    r2 = m % 5
    return (m << 3) | r2

nums = set()
for n in range(1, 50000000):
    R = trans(n)
    if R > 1444444416:
        break
    if 1111111110 <= R <= 1444444416:
        nums.add(R)

print(len(nums))