def trans(n):
    new_n = int(bin(n)[2:][:-1] + ("10" if n % 2 == 1 else "01"), 2)

    return new_n


for i in range(0, 4000):
    if trans(i) == 2018:
        print(i)
        break